import os
import re
import matplotlib.pyplot as plt 
import numpy as np
from matplotlib.ticker import FuncFormatter

# ----------- Parse log files -----------

def parse_line(line):
    """Extract variables: delay, time, num. Return None if not found."""
    match = re.findall(r'(delay|time|num)=\s*(\d+)', line)
    if not match:
        return None
    data = {k: int(v) for k, v in match}
    return data

def process_logs(folder):
    cs_path = os.path.join(folder, "cs.log")
    cr_path = os.path.join(folder, "cr.log")

    x1, y1 = [], []
    x2, y2 = [], []

    # ---- 1. Read cs.log ----
    cs_data = []
    with open(cs_path, "r", encoding="utf-8") as f:
        for line in f:
            data = parse_line(line)
            if data:
                cs_data.append(data)

    # Extract delay and time
    selected_cs = [d for d in cs_data if 81 <= d.get("num", -1) <= 91]
    x2 = [d["time"] for d in selected_cs]
    y2 = [d["delay"] for d in selected_cs]

    # Get time_start and time_end
    if selected_cs:
        time_start = selected_cs[0]["time"]
        time_end = selected_cs[-1]["time"]
    else:
        raise ValueError("ERROR")

    # ---- 2. Read cr.log ----
    with open(cr_path, "r", encoding="utf-8") as f:
        for line in f:
            data = parse_line(line)
            if data and "time" in data and "delay" in data:
                t = data["time"]
                if time_start <= t <= time_end:
                    x1.append(t)
                    y1.append(data["delay"])

    # ---- Remove the last element of x2, y2 ----
    if x2 and y2:
        x2 = x2[:-1]
        y2 = y2[:-1]

    return np.array(x1), np.array(y1), np.array(x2), np.array(y2)


# ----------- Plotting -----------

def plot_probe_delay(x1, y1, x2, y2, save_path):
    # Set global font to Times New Roman and update font sizes
    plt.rcParams.update({
        'font.family': 'Times New Roman',
        'axes.labelsize': 26,
        'xtick.labelsize': 24,
        'ytick.labelsize': 24,
    })

    # Shift x data
    shift = x1[0]  # Shift the minimum value close to the origin
    x1_shifted = x1 - shift
    x2_shifted = x2 - shift

    # Create canvas with 1:1 aspect ratio
    fig, ax = plt.subplots(figsize=(8, 8))

    # Plot receiver
    for xi, yi in zip(x1_shifted, y1):
        ax.plot([xi, xi - yi], [yi, yi], color='black', linewidth=2.5)
        ax.plot([xi - yi, xi - yi], [0, yi], color='black', linewidth=2.5)
        ax.plot([xi, xi], [0, yi], color='black', linewidth=2.5)
        if yi >= 10:
            ax.text((xi + (xi - yi)) / 2, yi, str(yi),
                    ha='center', va='bottom', fontsize=20, color='black')

    # Plot sender
    for xi, yi in zip(x2_shifted, y2):
        ax.plot([xi, xi - yi], [-yi, -yi], color='green', linewidth=2.5)
        ax.plot([xi - yi, xi - yi], [0, -yi], color='green', linewidth=2.5)
        ax.plot([xi, xi], [0, -yi], color='green', linewidth=2.5)
        if yi >= 10:
            ax.text((xi + (xi - yi)) / 2, -yi - 1, str(yi),
                    ha='center', va='top', fontsize=20, color='black')

    # Legend
    ax.bar(0, 1, color='black', label='Receiver',
           width=10, edgecolor='black', linewidth=2.5, bottom=-50)
    ax.bar(0, 1, color='green', label='Sender',
           width=10, edgecolor='green', linewidth=2.5, bottom=-50)

    # Reference line
    ax.axhline(0, color='black', linewidth=2.5, linestyle='--')

    # Labels
    ax.set_xlabel("Time (ms)")
    ax.set_ylabel("Recorded Delay (ms)")

    # Axis limits
    ax.set_xlim(0, max(max(x1_shifted), max(x2_shifted)) + 10)
    ax.set_ylim(-max(y2) - 8, max(y1) + 18)

    # x-axis ticks
    ax.set_xticks(np.arange(0, max(max(x1_shifted), max(x2_shifted)) + 20, 50))

    # Format y-axis as absolute values
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{abs(int(x))}'))

    # Legend
    ax.legend(loc='upper right', fontsize=22, bbox_to_anchor=(1, 1.0))

    # Grid
    ax.grid(axis='y', linestyle='--', alpha=0.7)

    # Save + show
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, format="pdf")
    plt.show()


# ----------- Main -----------

if __name__ == "__main__":
    folder = r"..\RawData"  # Change to your actual directory
    x1, y1, x2, y2 = process_logs(folder)

    # Save PDF in the same folder
    save_path = os.path.join(folder, "Experiment2.pdf")
    plot_probe_delay(x1, y1, x2, y2, save_path)
