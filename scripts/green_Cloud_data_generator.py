import pandas as pd
import numpy as np
import os

def generate_green_data(num_rows=1000):
    np.random.seed(42)
    data = {
        "timestamp": pd.date_range(start="2025-08-01", periods=num_rows, freq="min"),
        "server_cpu_usage": np.random.randint(10, 100, num_rows),
        "server_memory_usage": np.random.randint(10, 100, num_rows),
        "active_users": np.random.randint(50, 500, num_rows),
        "power_consumption": np.random.uniform(100, 500, num_rows)  # watts
    }

    df = pd.DataFrame(data)

    # Carbon footprint estimate (simple formula: power * 0.0007 kg CO2 per watt-min)
    df["carbon_emission"] = df["power_consumption"] * 0.0007

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/green_cloud_logs.csv", index=False)
    print("✅ Green cloud dataset generated: data/green_cloud_logs.csv")

if __name__ == "__main__":
    generate_green_data()
