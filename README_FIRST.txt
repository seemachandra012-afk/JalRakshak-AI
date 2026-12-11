JALRAKSHAK AI PRO — START HERE
==============================

This is a fresh, rebuilt version. It does not modify your old folder.

1) Extract this ZIP to a simple folder, for example:
   C:\JalRakshak_AI_Pro

2) Open the extracted JalRakshak_AI_Pro folder in File Explorer.
   Click the address bar, type cmd, press Enter.

3) Run these commands one at a time:

   python -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt
   python app.py

4) Open Chrome:
   http://127.0.0.1:5000

IMPORTANT FEATURES
------------------
- Responsive professional dashboard
- English, Hindi and Marathi interface
- Live camera capture and image upload
- Crop analysis endpoint: safe demo until API key is configured
- Optional Gemini image analysis (Google Gen AI SDK) (API key stays on server)
- Weather lookup using Open-Meteo
- Transparent rule-based irrigation guidance
- Water-use comparison calculator
- ESP32 sensor endpoint and example sketch
- Creator credits configurable in .env
- Dockerfile and Gunicorn command for cloud deployment

ADD CREATOR NAMES
-----------------
1) Make a copy of .env.example named .env (no extra .txt extension).
2) Open .env in Notepad.
3) Change CREATORS=Creator One, Creator Two to your real team names.
4) Save and restart the app.

ENABLE REAL AI IMAGE ANALYSIS
-----------------------------
1) Create an API key with parent/teacher guidance and review usage/billing limits.
2) Add it to GEMINI_API_KEY= in your private .env file.
3) Install packages (already included in requirements.txt).
4) Restart app.py.
Never paste the key into HTML/JavaScript or commit .env to a public repository.
The AI provides possible observations, not a confirmed diagnosis or chemical prescription.

CAMERA
------
Camera access is supported on localhost and HTTPS. If blocked, allow Camera
for 127.0.0.1 in Chrome site settings. You can always upload an image instead.

WEATHER
-------
Weather search uses Open-Meteo geocoding and forecast services. Internet required.

PUBLISH ONLINE
--------------
For a public permanent URL, deploy this Flask app to Google Cloud Run using
the included Dockerfile. Cloud Run setup may require a Google Cloud project,
billing account and adult supervision. Do not publish API keys or personal data.
For Cloud Run, set GEMINI_API_KEY and CREATORS as server environment variables.
A Cloud Run URL remains accessible while the service and account are maintained.

HONEST PROJECT CLAIMS
---------------------
The irrigation module is rule-based, not trained AI. Water-use values must be
measured in real comparable trials. Soil sensor readings require calibration.
AI image observations require human verification. Do not claim verified disease
accuracy or water savings without test data.
