import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
data = pd.read_csv("student_data.csv")

# Input features
X = data[['marks', 'attendance', 'study_hours']]

# Output target
y = data['result']

# Create ML model
model = DecisionTreeClassifier()

# Train model
model.fit(X, y)

# Save trained model
joblib.dump(model, "model.pkl")

print("===================================")
print(" MACHINE LEARNING MODEL TRAINED ")
print("===================================")

print("\nDataset Loaded Successfully")
print("Model Training Completed")
print("Model Saved as model.pkl")