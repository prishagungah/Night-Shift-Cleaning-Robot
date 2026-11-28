# SOB 22 

import serial
import time

SERIAL_PORT = 'COM7'
BAUD_RATE = 9600

def main():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)  # Wait for Arduino auto-reset upon serial connection
        print(f"Connected to {SERIAL_PORT}. Reading sensor data...\n")

        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                parts = line.split(',')

                if len(parts) == 2:
                    try:
                        # Save into appropriate variables
                        light_pct = float(parts[0])
                        distance_cm = float(parts[1])

                        print(f"Light: {light_pct:5.1f}% | Distance: {distance_cm:6.1f} cm")
                    except ValueError:
                        continue  # Skip partial/corrupted startup lines

    except serial.SerialException as e:
        print(f"Serial Error: {e}")
    except KeyboardInterrupt:
        print("\nStopped by user.")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()

if __name__ == "__main__":
    main()
