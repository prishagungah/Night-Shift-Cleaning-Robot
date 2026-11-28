// Fill in your Blynk Device Info from blynk.cloud BEFORE including BlynkSimpleWiFiNINA.h
#define BLYNK_TEMPLATE_ID   "TMPL2EJVCrX06"
#define BLYNK_TEMPLATE_NAME "Night-Shift Robot"
#define BLYNK_AUTH_TOKEN    "89Io--1XkaewmnGhEPrF3E0xSgawbsrs"

#define BLYNK_PRINT Serial

#include <SPI.h>
#include <WiFiNINA.h>
#include <BlynkSimpleWiFiNINA.h>

// Your Wi-Fi credentials (Note: MKR 1010 only supports 2.4 GHz Wi-Fi)
char ssid[] = "WiFi name";
char pass[] = "Password";

// Variables to store incoming data from Arduino UNO
float latestLightPct = 0.0;
float latestDistanceCm = 0.0;
bool hasNewData = false;

// Non-blocking 15-second upload timer (SOB 24 requirement)
unsigned long lastUploadTime = 0;
const unsigned long UPLOAD_INTERVAL = 15000; // 15,000 ms = 15 seconds

void setup() {
  // USB Serial for debugging on your PC
  Serial.begin(9600);
  
  // Hardware Serial1 on Pins 13 (RX) & 14 (TX) to listen to the Arduino UNO
  Serial1.begin(9600);

  Serial.println("Connecting to Wi-Fi and Blynk...");
  Blynk.begin(BLYNK_AUTH_TOKEN, ssid, pass);
}

void loop() {
  // Keep Blynk connection alive (auto-reconnects if Wi-Fi drops)
  if (Blynk.connected()) {
    Blynk.run();
  }

  // 1. Continuously read incoming data from Arduino UNO over Serial1
  // Expected format from UNO: "light_pct,distance_cm\n" (e.g., "42.5,18.3")
  if (Serial1.available() > 0) {
    String incomingLine = Serial1.readStringUntil('\n');
    incomingLine.trim();

    int commaIndex = incomingLine.indexOf(',');
    if (commaIndex > 0) {
      String lightStr = incomingLine.substring(0, commaIndex);
      String distStr = incomingLine.substring(commaIndex + 1);

      latestLightPct = lightStr.toFloat();
      latestDistanceCm = distStr.toFloat();
      hasNewData = true;

      Serial.print("Received from UNO -> Light: ");
      Serial.print(latestLightPct);
      Serial.print("% | Distance: ");
      Serial.print(latestDistanceCm);
      Serial.println(" cm");
    }
  }

  // 2. Non-blocking upload to Blynk every 15 seconds
  unsigned long currentMillis = millis();
  if (hasNewData && (currentMillis - lastUploadTime >= UPLOAD_INTERVAL)) {
    lastUploadTime = currentMillis;

    if (Blynk.connected()) {
      Blynk.virtualWrite(V0, latestLightPct);   // Field 1: Light Percentage
      Blynk.virtualWrite(V1, latestDistanceCm); // Field 2: Distance (cm)
      Serial.println(">> Uploaded to Blynk (V0 & V1)");
    } else {
      Serial.println("Warning: Blynk disconnected. Will retry in 15s...");
      Blynk.connect(); // Non-blocking reconnection attempt
    }
  }
}