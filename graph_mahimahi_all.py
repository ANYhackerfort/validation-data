import math
import matplotlib.pyplot as plt
from pathlib import Path

# === Base directory for outputs ===
BASE_DIR = Path(__file__).resolve().parent / "outputs" / "cset-core-duo"

# === Packet size (bytes) ===
PACKET_SIZE = 1200  # adjust if needed

def read_queue_data(filename, mode="bytes"):
    x, y, ms = [], [], 0
    with open(filename, "r", errors="ignore") as f:
        for line in f:
            if "queue size in bytes:" in line:
                parts = line.strip().split(":")
                if len(parts) == 2:
                    try:
                        value = int(parts[1].strip())
                        if mode == "packets":
                            value = value / PACKET_SIZE
                        x.append(ms)
                        y.append(value)
                        ms += 16
                    except ValueError:
                        pass
    return x, y

# === Ask user once ===
mode = input("Plot queue in [bytes/packets]: ").strip().lower()
if mode not in {"bytes", "packets"}:
    raise ValueError("Mode must be 'bytes' or 'packets'")

# === Collect output files ===
files = sorted(BASE_DIR.glob("output_duo*.txt"))
if not files:
    raise RuntimeError("No output_duo*.txt files found.")

n = len(files)

# === Grid size ===
cols = math.ceil(math.sqrt(n))
rows = math.ceil(n / cols)

fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 3 * rows))
axes = axes.flatten()

for ax, file_path in zip(axes, files):
    x, y = read_queue_data(file_path, mode)
    ax.plot(x, y, linewidth=1)
    ax.set_title(file_path.name, fontsize=9)
    ax.set_xlabel("Time (ms)")
    ax.set_ylabel(f"Queue ({mode})")
    ax.grid(True)

# === Turn off unused axes ===
for ax in axes[len(files):]:
    ax.axis("off")

plt.tight_layout()
plt.show()
plt.close()
