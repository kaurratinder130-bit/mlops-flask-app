
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

# Load the dataset
df = pd.read_csv("data/mlb_players.csv")

# Independent variable
X = df[["Weight"]]

# Dependent variable
y = df["Height"]

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "model.joblib")

print("Model trained successfully!")
print("Model saved as model.joblib")
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)
