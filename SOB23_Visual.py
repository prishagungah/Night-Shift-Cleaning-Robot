import csv
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

CSV_FILENAME = 'robot_telemetry.csv'
night_threshold = 50
obstacle_threshold = 15.0

def plot_telemetry():
    timestamps, lights, distances = [], [], []

    with open(CSV_FILENAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            timestamps.append(datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S'))
            lights.append(float(row['light_pct']))
            # Cap display distance at 100 cm so close-range obstacle dips (<15 cm) are easy to see
            distances.append(min(float(row['distance_cm']), 100.0))

    if not timestamps:
        print("No data found in CSV.")
        return

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    fig.suptitle('Night-Shift Cleaning Robot: Telemetry Overview', fontsize=14, fontweight='bold')

    # Top Chart: Light Percentage
    ax1.plot(timestamps, lights, color='goldenrod', linewidth=2, label='Light (%)')
    ax1.axhline(night_threshold, color='navy', linestyle='--', label=f'NIGHT Threshold ({night_threshold}%)')
    ax1.set_ylabel('Light (%)')
    ax1.set_ylim(0, 105)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc='upper right')

    # Bottom Chart: Obstacle Distance
    ax2.plot(timestamps, distances, color='teal', linewidth=2, label='Distance (cm, capped at 100)')
    ax2.axhline(obstacle_threshold, color='crimson', linestyle='--', label=f'OBSTACLE Alert ({obstacle_threshold} cm)')
    ax2.set_ylabel('Distance (cm)')
    ax2.set_xlabel('Time')
    ax2.set_ylim(0, 105)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc='upper right')

    # Format x-axis timestamps cleanly
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig('telemetry_chart.png', dpi=300)
    plt.show()

if __name__ == "__main__":
    plot_telemetry()
