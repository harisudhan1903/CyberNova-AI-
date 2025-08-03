import pandas as pd
import numpy as np
import os

def generate_logs(num_rows=1000):
    print("🚀 Starting log generation...", flush=True)
    np.random.seed(42)

    timestamps = pd.date_range(start="2025-08-01", periods=num_rows, freq="min")
    print(f"✅ Generated timestamps: {len(timestamps)} rows", flush=True)

    data = {
        "timestamp": timestamps,
        "cpu_usage": np.random.randint(10, 100, num_rows),
        "memory_usage": np.random.randint(10, 100, num_rows),
        "disk_io": np.random.randint(50, 500, num_rows),
        "network_latency": np.random.randint(1, 300, num_rows),
    }

    df = pd.DataFrame(data)
    print("📊 Sample Data:\n", df.head(), flush=True)

    # Incident column
    df["incident"] = ((df["cpu_usage"] > 90) |
                      (df["memory_usage"] > 90) |
                      (df["network_latency"] > 200)).astype(int)
    print("✅ Incident column added", flush=True)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/server_logs.csv", index=False)

    print(f"🎉 Dataset generated successfully with {len(df)} rows at: data/server_logs.csv", flush=True)

if __name__ == "__main__":
    generate_logs(1000)
