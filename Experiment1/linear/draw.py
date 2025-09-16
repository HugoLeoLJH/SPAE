import re
import matplotlib.pyplot as plt
from collections import defaultdict
import os
import matplotlib
import matplotlib.font_manager as fm

# Force matplotlib to use Agg backend instead of TkAgg to avoid font issues
matplotlib.use('Agg')

# Define different colors and markers for groups
COLORS = ["orange", "#4D4D4D", "#1F77B4", "#D62728", "#2CA02C", "#9467BD"]

# Define markers for each browser group
MARKERS = ['D', 'o', '^', '+', 'x', '*']

# Directory containing log files - using raw string to avoid any encoding issues
log_dir = r"D:\linear\data"

# Store data for all groups
all_groups_r_data = {}  # group_name -> (n -> list of K1 + K2)
all_groups_s_data = {}  # group_name -> (n -> K)

# Get all possible group names (assuming files are named "letter+r.log" and "letter+s.log")
groups = ['s', 't', 'c', 'e', 'o', 'f']  # Add 't' for Tor

# Parse log files for each group
for idx, group in enumerate(groups):
    if idx >= 6:  # Limit to maximum 6 groups
        break
    
    # Parse r.log file for each group
    r_log_file = os.path.join(log_dir, f"{group}r.log")
    r_data = defaultdict(list)  # N -> list of K1 + K2
    
    buffer_k2 = []
    current_n = 0
    
    try:
        with open(r_log_file, "r", encoding="utf-8") as f:
            print(r_log_file)
            for line in f:
                line = line.strip()
                if 'delay' not in line:
                    continue
                    
                if "num=" in line:
                    if group == 's':
                        # Special handling for group 's'
                        match = re.search(r'delay=\s*–\s*(\d+)\s*–\s*"num="\s*–\s*(\d+)', line)
                    else:
                        # Default regex for other groups
                        match = re.search(r"delay=\s*(\d+)\s+num=\s*(\d+)", line)
                    if match:
                        k = int(match.group(1))
                        n = int(match.group(2))
                        r_data[n].extend(buffer_k2)
                        r_data[n].append(k)
                        buffer_k2 = []
                        print(r_log_file, k, n, "num")
                        current_n += 1
                elif "delay" in line:
                    if group == 's':
                        # Special handling for group 's', allowing the '–' symbol
                        match = re.search(r"delay=\s*(?:–\s*)*(\d+)", line)
                    else:
                        # Default regex for other groups
                        match = re.search(r"delay=\s*(\d+)", line)
                    if match:
                        k1 = int(match.group(1))
                        buffer_k2.append(k1)
                        #print(r_log_file, k1)
                        
    except FileNotFoundError:
        print(f"Warning: File not found {r_log_file}")
        continue
    except Exception as e:
        print(f"Error reading {r_log_file}: {e}")
        continue
        
    all_groups_r_data[group] = r_data
    
    # Parse s.log file for each group
    s_log_file = os.path.join(log_dir, f"{group}s.log")
    s_data = {}  # N -> K
    
    try:
        with open(s_log_file, "r", encoding="utf-8") as f:
            print(s_log_file)
            for line in f:
                line = line.strip()
                if 'delay' not in line:
                    continue
                    
                if group == 's':
                    # Special handling for group 's'
                    match = re.search(r'delay=\s*–\s*(\d+)\s*–\s*"num="\s*–\s*(\d+)', line)

                else:
                    # Default regex for other groups
                    match = re.search(r"delay=\s*(\d+)\s+num=\s*(\d+)", line)
                    
                if match:
                    k = int(match.group(1))
                    n = int(match.group(2))
                    s_data[n] = k
                    print(s_log_file, k, n, "num")
    except FileNotFoundError:
        print(f"Warning: File not found {s_log_file}")
        continue
    except Exception as e:
        print(f"Error reading {s_log_file}: {e}")
        continue
        
    all_groups_s_data[group] = s_data

# Create plot
plt.figure(figsize=(6, 6)) 

# Set a basic font that should be available everywhere
plt.rcParams['font.family'] = 'monospace'

# Find maximum values for all data to set axis range
max_x = 0
max_y = 0

# Map group names to browser names
group_to_browser = {
    'c': 'Chrome',
    'e': 'Edge',
    'o': 'Opera',
    'f': 'Firefox',
    't': 'Tor',
    's': 'Safari'
}

# Plot scatter plot for each group
for idx, group in enumerate(groups):
    print(group)
    
    if idx >= 6 or group not in all_groups_r_data or group not in all_groups_s_data:
        continue
        
    r_data = all_groups_r_data[group]
    s_data = all_groups_s_data[group]
    
    color = COLORS[idx % len(COLORS)]
    marker = MARKERS[idx % len(MARKERS)]
    
    # Update maximum values
    if s_data:
        max_x = max(max_x, max(s_data.values()))
    
    # Plot scatter points for each N
    for n in sorted(s_data.keys()):
        if n>3:
            print(n)
            if n % 2 == 0:
                continue
            x = s_data[n]
            y_values = r_data.get(n, [])
            
            for y in y_values:
                # Set the label for the first point of each group
                plt.scatter(x, y, color=color, marker=marker, label=group_to_browser.get(group, f'Group {group}') if y == y_values[0] else "")
                max_y = max(max_y, y)

# Remove duplicate legend entries
handles, labels = plt.gca().get_legend_handles_labels()
by_label = dict(zip(labels, handles))

# Create a FontProperties object for Times New Roman
font_properties = fm.FontProperties(family='Times New Roman')

# Use the FontProperties object in the legend
plt.legend(by_label.values(), by_label.keys(), loc='upper left', fontsize=12, prop=font_properties)

# Set x-axis and y-axis tick font size with Times New Roman
plt.xticks(fontsize=17, family='Times New Roman')
plt.yticks(fontsize=17, family='Times New Roman')

# Set axis labels with Times New Roman
plt.xlabel('Payload Duration (ms)', fontsize=19, family='Times New Roman')
plt.ylabel('Probe Delay (ms)', fontsize=19, family='Times New Roman')
plt.grid(False)

# Set axis range and ticks
plt.axis('scaled')  # Keep coordinate ratio consistent
plt.xticks(range(0, max_x + 101, 100))
plt.yticks(range(0, max_y + 101, 100))
plt.xlim(0, max_x + 50)
plt.ylim(0, max_y + 50)

# Add "Delayed" annotation at the middle-upper position in red
plt.annotate('Delayed', 
             xy=(max_x * 0.40, max_y * 0.55),  # Position at middle-upper
             fontsize=18, 
             ha='center',  # Center horizontally
             weight='bold',  # Bold
             color='red',  # Red color
             fontproperties=font_properties)  # Use Times New Roman

# Add "Not Delayed" annotation at the lower-right position in red
plt.annotate('Not Delayed', 
             xy=(max_x * 0.65, max_y * 0.06),  # Position at lower-right
             fontsize=18, 
             ha='center',  # Center horizontally
             weight='bold',  # Bold
             color='red',  # Red color
             fontproperties=font_properties)  # Use Times New Roman

# Save image and display 
plt.tight_layout()

# Save figure without displaying (to avoid tkinter)
output_file = os.path.join(log_dir, "Experiment1.pdf")
plt.savefig(output_file, dpi=300)
print(f"Plot saved to: {output_file}")

# Optional: Comment out plt.show() to avoid tkinter-related errors
# plt.show()
