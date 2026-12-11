/*
  JalRakshak AI - ESP32 soil moisture telemetry starter.
  Use a suitable capacitive sensor and calibrate dry/wet readings.
  This example sends readings to a server on the same trusted network.
  Replace SERVER_IP with your computer's local IP address.
*/
#include <WiFi.h>
#include <HTTPClient.h>
const char* WIFI_NAME = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* SERVER_IP = "192.168.1.10";
const int SENSOR_PIN = 34;
const int DRY_RAW = 3200; // calibrate for your sensor
const int WET_RAW = 1400; // calibrate for your sensor
void setup() {
  Serial.begin(115200);
  WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
  Serial.println("\nWiFi connected");
}
void loop() {
  int raw = analogRead(SENSOR_PIN);
  int moisture = constrain(map(raw, DRY_RAW, WET_RAW, 0, 100), 0, 100);
  Serial.printf("Raw: %d | Estimated moisture: %d%%\n", raw, moisture);
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    String url = String("http://") + SERVER_IP + ":5000/api/sensor";
    http.begin(url);
    http.addHeader("Content-Type", "application/json");
    int code = http.POST(String("{\"moisture\":") + moisture + "}");
    Serial.printf("Server response: %d\n", code);
    http.end();
  }
  delay(10000);
}
