import matplotlib.pyplot as plt
from pathlib import Path

# === Base directory for outputs ===
BASE_DIR = Path(__file__).resolve().parent / "outputs" / "cset-core-l4s"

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
                            value /= PACKET_SIZE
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
files = sorted(BASE_DIR.glob("output_l4s*.txt"))
if not files:
    raise RuntimeError("No output_l4s*.txt files found.")

# === Plot one-by-one ===
for file_path in files:
    x, y = read_queue_data(file_path, mode)

    plt.figure(figsize=(10, 4))

    # Thin connecting line
    plt.plot(x, y, linewidth=0.6, alpha=0.7)

    # Actual samples as dots
    plt.scatter(x, y, s=6, alpha=0.9)

    plt.title(file_path.name)
    plt.xlabel("Time (ms)")
    plt.ylabel(f"Queue ({mode})")
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()
    plt.close()
