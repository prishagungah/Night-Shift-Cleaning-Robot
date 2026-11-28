# SOB 23

import serial
import csv
import time
from datetime import datetime

SERIAL_PORT = 'COM7'  # Match your Arduino COM port
BAUD_RATE = 9600
CSV_FILENAME = 'robot_telemetry.csv'

# Derived Feature Thresholds
night_threshold = 85   # Below 25% light = NIGHT mode
obstacle_threshold = 15.0  # Below 15 cm = OBSTACLE alert

def evaluate_status(light_pct, distance_cm):
    night_mode = light_pct < night_threshold
    obstacle_alert = distance_cm < obstacle_threshold
    return night_mode, obstacle_alert

def main():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)
        print(f"Logging to {CSV_FILENAME}... Press Ctrl+C after 2+ minutes to stop.\n")

        with open(CSV_FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write CSV Header
            writer.writerow(['timestamp', 'light_pct', 'distance_cm', 'night_mode', 'obstacle_alert'])

            while True:
                if ser.in_waiting > 0:
                    line = ser.readline().decode('utf-8', errors='ignore').strip()
                    parts = line.split(',')

                    if len(parts) == 2:
                        try:
                            light_pct = float(parts[0])
                            distance_cm = float(parts[1])
                            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                            night_mode, obstacle_alert = evaluate_status(light_pct, distance_cm)

                            # Save row to CSV and flush immediately so data isn't lost on Ctrl+C
                            writer.writerow([timestamp, light_pct, distance_cm, night_mode, obstacle_alert])
                            file.flush()

                            status_str = f"{'NIGHT' if night_mode else 'DAY'} | {'OBSTACLE!' if obstacle_alert else 'CLEAR'}"
                            print(f"[{timestamp}] Light: {light_pct:5.1f}% | Dist: {distance_cm:6.1f} cm | {status_str}")

                        except ValueError:
                            continue

    except serial.SerialException as e:
        print(f"Serial Error: {e}")
    except KeyboardInterrupt:
        print(f"\nLogging stopped. Data saved to {CSV_FILENAME}.")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()

if __name__ == "__main__":
    main()
