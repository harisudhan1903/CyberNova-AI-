import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Load dataset
df = pd.read_csv("data/threat_logs.csv")
print(f"✅ Threat dataset loaded: {df.shape}")

X = df[["failed_logins", "unusual_port_access", "file_changes", "data_exfiltration"]]
y = df["threat"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("🎯 Accuracy:", accuracy_score(y_test, y_pred))
print("📊 Classification Report:\n", classification_report(y_test, y_pred))

joblib.dump(model, "models/threat_model.pkl")
print("✅ Threat model saved to models/threat_model.pkl")
