/* MediSense IoT - ESP32 reference firmware
   Demonstrates sensor acquisition, threshold alerts and HTTP telemetry.
   Replace simulated read functions with your physical sensor libraries when hardware is available. */
#include <WiFi.h>
#include <HTTPClient.h>
const char* WIFI_SSID = "YOUR_WIFI";
const char* WIFI_PASSWORD = "YOUR_PASSWORD";
const char* API_URL = "http://YOUR_PC_IP:8000/readings";
float readHeartRate(){ return 78.0 + random(-8,9); }
float readSpO2(){ return 97.0 + random(-2,3); }
float readTemperature(){ return 36.7 + random(-4,5)/10.0; }
void setup(){ Serial.begin(115200); WiFi.begin(WIFI_SSID,WIFI_PASSWORD); while(WiFi.status()!=WL_CONNECTED){delay(500);Serial.print('.');} Serial.println("\nConnected"); }
void loop(){
  float hr=readHeartRate(), spo2=readSpO2(), temp=readTemperature();
  bool alert=(hr<50||hr>120||spo2<94||temp>38.0);
  Serial.printf("HR %.1f | SpO2 %.1f | Temp %.1f | %s\n",hr,spo2,temp,alert?"ALERT":"NORMAL");
  if(WiFi.status()==WL_CONNECTED){ HTTPClient http; http.begin(API_URL); http.addHeader("Content-Type","application/json"); String body="{\"device_id\":\"ESP32-01\",\"heart_rate\":"+String(hr,1)+",\"spo2\":"+String(spo2,1)+",\"temperature\":"+String(temp,1)+"}"; int code=http.POST(body); Serial.printf("HTTP %d\n",code); http.end(); }
  delay(2000);
}
