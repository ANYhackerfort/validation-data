import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from pathlib import Path

# === Base directory for outputs ===
BASE_DIR = Path(__file__).resolve().parent / "outputs"

def read_queue_data(filename):
    x, y, ms = [], [], 0
    with open(filename, "r") as f:
        for line in f:
            if "queue size in bytes:" in line:
                parts = line.strip().split(":")
                if len(parts) == 2:
                    try:
                        value = int(parts[1].strip())
                        x.append(ms)
                        y.append(value)
                        ms += 16
                    except ValueError:
                        pass
    return x, y

while True:
    user_input = input("Enter output number (or 'q' to quit): ").strip()

    if user_input.lower() in {"q", "quit"}:
        break

    if not user_input.isdigit():
        print("Please enter a valid number.")
        continue

    file_path = BASE_DIR / f"output_{user_input}.txt"

    if not file_path.exists():
        print(f"{file_path} not found.")
        continue

    x, y = read_queue_data(file_path)

    plt.figure()
    plt.plot(x, y, marker="o", linestyle="-", markersize=3, label=file_path.name)
    plt.xlabel("Time (ms) | 16 ms per point")
    plt.ylabel("Queue Size (bytes)")
    plt.title(f"Queue Size Over Time: {file_path.name}")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
    plt.close()
