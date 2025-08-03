import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
df = pd.read_csv("data/green_cloud_logs.csv")
print("✅ Dataset loaded:", df.shape)

X = df[["server_cpu_usage", "server_memory_usage", "active_users"]]
y = df["power_consumption"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build model
model = LinearRegression()
model.fit(X_train, y_train)

print("🎯 Model trained successfully.")

joblib.dump(model, "models/green_model.pkl")
print("✅ Green optimization model saved.")
