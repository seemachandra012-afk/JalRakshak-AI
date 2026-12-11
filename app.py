import os, json, datetime
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import requests

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

CREATORS = [x.strip() for x in os.getenv("CREATORS", "Add creator names in .env").split(",") if x.strip()]
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

@app.get("/")
def home():
    return render_template("index.html", creators=CREATORS)

@app.get("/api/health")
def health():
    return jsonify({"status":"ok", "ai_configured": bool(GEMINI_API_KEY)})

@app.post("/api/irrigation")
def irrigation():
    data = request.get_json(silent=True) or {}
    try:
        moisture = float(data.get("moisture", 35))
        threshold = float(data.get("threshold", 35))
        crop = str(data.get("crop", "General crop"))[:50]
        area = max(0.0, float(data.get("area", 1)))
    except (TypeError, ValueError):
        return jsonify({"error":"Please enter valid numeric values."}), 400
    if not 0 <= moisture <= 100 or not 0 <= threshold <= 100:
        return jsonify({"error":"Moisture and threshold must be between 0 and 100."}), 400
    needs_water = moisture < threshold
    # Transparent demonstration estimate only; replace with calibrated field measurements.
    estimated_litres = round(area * max(0, threshold - moisture) * 2, 1) if needs_water else 0
    return jsonify({
        "crop": crop,
        "moisture_percent": moisture,
        "recommendation": "Soil moisture is below your configured threshold. Check the crop stage and soil before irrigating." if needs_water else "Moisture is at or above your configured threshold. Recheck later; avoid watering automatically based on this reading alone.",
        "status": "check_irrigation" if needs_water else "monitor",
        "illustrative_water_estimate_litres": estimated_litres,
        "note":"This is a configurable rule-based demonstration, not an agronomic prescription. Calibrate thresholds for your crop, soil and growth stage."
    })

@app.get("/api/weather")
def weather():
    try:
        lat = float(request.args.get("lat", "22.7196"))
        lon = float(request.args.get("lon", "75.8577"))
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError()
    except ValueError:
        return jsonify({"error":"Invalid coordinates."}), 400
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {"latitude":lat,"longitude":lon,"current":"temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m","daily":"precipitation_probability_max,precipitation_sum","timezone":"auto","forecast_days":1}
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        payload = r.json()
        return jsonify({"source":"Open-Meteo","current":payload.get("current",{}),"daily":payload.get("daily",{})})
    except requests.RequestException:
        return jsonify({"error":"Weather service is temporarily unavailable. Please try again."}), 502

@app.post("/api/crop-analysis")
def crop_analysis():
    if not GEMINI_API_KEY:
        return jsonify({
            "mode":"demo",
            "message":"AI is not connected yet. Add GEMINI_API_KEY to your private .env file to enable real image analysis.",
            "observations":[
                "The image has been received by the website.",
                "A reliable diagnosis cannot be produced without an image-analysis model."
            ],
            "recommendations":[
                "Check both sides of the leaf and inspect several plants.",
                "Note the crop name, plant age, recent weather and watering pattern.",
                "Ask a local agricultural extension worker before applying any pesticide or treatment."
            ],
            "confidence":"Not assessed"
        })
    image = request.files.get("image")
    if not image:
        return jsonify({"error":"Please capture or choose a crop image first."}), 400
    if image.mimetype not in ["image/jpeg","image/png","image/webp"]:
        return jsonify({"error":"Please use a JPG, PNG or WEBP image."}), 400
    raw = image.read()
    if len(raw) > 7 * 1024 * 1024:
        return jsonify({"error":"Image must be smaller than 7 MB."}), 400
    try:
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=GEMINI_API_KEY)
        prompt = """You are a cautious agricultural observation assistant. Examine this crop image.
Return JSON only with keys: crop_guess, visible_observations (array), possible_causes (array), safe_next_steps (array), confidence (Low/Medium only), limitations.
Do not claim a certain disease diagnosis from one photo. Do not prescribe pesticide, chemical dosage, or treatment. Mention that a qualified local agricultural expert should confirm before any treatment. If image is unclear, say so."""
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=[prompt, types.Part.from_bytes(data=raw, mime_type=image.mimetype)]
        )
        text = (response.text or "").strip()
        if text.startswith("```"):
            text = text.split("\n",1)[-1].rsplit("```",1)[0].strip()
        try:
            result = json.loads(text)
        except json.JSONDecodeError:
            result = {"crop_guess":"Uncertain","visible_observations":[text[:2500]],"possible_causes":["Could not structure the model response."],"safe_next_steps":["Retake a clear image in natural light and consult a local agricultural expert."],"confidence":"Low","limitations":"AI output needs human verification."}
        result["mode"] = "ai"
        result["disclaimer"] = "AI observations are not a confirmed diagnosis. Confirm locally before taking crop-treatment decisions."
        return jsonify(result)
    except Exception as e:
        app.logger.exception("Crop analysis failed")
        return jsonify({"error":"AI analysis could not be completed. Check the API configuration and try again."}), 502

@app.post("/api/sensor")
def sensor():
    data = request.get_json(silent=True) or {}
    try:
        moisture = float(data["moisture"])
        if not 0 <= moisture <= 100: raise ValueError()
    except (KeyError, TypeError, ValueError):
        return jsonify({"error":"Send a moisture value between 0 and 100."}), 400
    return jsonify({"received":True,"moisture":moisture,"received_at":datetime.datetime.now(datetime.timezone.utc).isoformat()})

@app.get("/api/config")
def config():
    return jsonify({"creators":CREATORS,"ai_configured":bool(GEMINI_API_KEY)})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
