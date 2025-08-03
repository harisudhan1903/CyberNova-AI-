import pandas as pd
import numpy as np
import os

def generate_threat_logs(num_rows=1000):
    np.random.seed(42)
    data = {
        "timestamp": pd.date_range(start="2025-08-01", periods=num_rows, freq="min"),
        "failed_logins": np.random.randint(0, 20, num_rows),
        "unusual_port_access": np.random.randint(0, 2, num_rows),
        "file_changes": np.random.randint(0, 10, num_rows),
        "data_exfiltration": np.random.uniform(0, 1000, num_rows),
    }

    df = pd.DataFrame(data)

    # Threat label: If failed logins > 10, unusual port = 1 or data exfiltration > 500
    df["threat"] = ((df["failed_logins"] > 10) |
                    (df["unusual_port_access"] == 1) |
                    (df["data_exfiltration"] > 500)).astype(int)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/threat_logs.csv", index=False)
    print("✅ Threat dataset generated: data/threat_logs.csv")

if __name__ == "__main__":
    generate_threat_logs()
