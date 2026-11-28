const int ldr_pin = A0;    // LDR pin 
const int trig_pin = 9;   // Trig pin of HC-SR04
const int echo_pin = 10;  // Echo pin of HC-SR04

void setup() {
  Serial.begin(9600); // Starts UART serial communication and sets a baud rate of 9600 bits per second
  pinMode(trig_pin, OUTPUT); // Configures Trig pin to act as an output i.e. drive voltage changes
  pinMode(echo_pin, INPUT); // Configures Echo pin to act as an input i.e. read voltage changes 
}

void loop() {
  // 1. Read Analog LDR  and convert to 0 - 100%
  int rawLight = analogRead(ldr_pin);
  float lightPct = ((1023 - rawLight) / 1023.0) * 100.0;

  // 2. Trigger Ultrasonic pulse
  digitalWrite(trig_pin, LOW);
  delayMicroseconds(2);
  digitalWrite(trig_pin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trig_pin, LOW);

  long duration = pulseIn(echo_pin, HIGH, 30000);
  float distanceCm;

// pulseIn returns 0 if no sound wave echo is detected 
  if (duration == 0) {
    distanceCm = 400.0; // No echo detected = clear path (400 cm max range)
  } else {
    distanceCm = (duration * 0.0343) / 2.0;
  }

  // 3. Send formatted line over Serial: light_pct,distance_cm
  Serial.print(lightPct, 1);
  Serial.print(",");
  Serial.println(distanceCm, 1);

  delay(1000);
}

