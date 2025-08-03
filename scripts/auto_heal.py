import pandas as pd
import joblib
import random
import time

# Load trained model
model = joblib.load("models/incident_model.pkl")

def healing_action(issue_type):
    """
    Simulates different healing actions based on issue type.
    """
    actions = {
        "cpu": "Restarting high CPU process...",
        "memory": "Clearing memory cache...",
        "network": "Rerouting network traffic...",
        "service": "Restarting service...",
    }
    print(f"⚙️ Auto-Healing Action: {actions.get(issue_type, 'Running default healing script...')}")
    time.sleep(1)  # simulate action duration
    print("✅ Healing completed.\n")

def predict_and_heal(new_logs):
    features = ["cpu_usage", "memory_usage", "disk_io", "network_latency"]

    # Make predictions
    predictions = model.predict(new_logs[features])

    for i, pred in enumerate(predictions):
        if pred == 1:
            print("🚨 Incident predicted! Executing auto-healing...")
            row = new_logs.iloc[i]

            # Determine issue type
            if row["cpu_usage"] > 90:
                healing_action("cpu")
            elif row["memory_usage"] > 90:
                healing_action("memory")
            elif row["network_latency"] > 200:
                healing_action("network")
            else:
                healing_action("service")
        else:
            print("✅ System healthy. No action needed.\n")

if __name__ == "__main__":
    # Simulate incoming server logs (take last 5 rows from dataset)
    df = pd.read_csv("data/server_logs.csv").tail(5)
    print("📥 New incoming logs:\n", df, "\n")
    predict_and_heal(df)
