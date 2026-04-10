import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("data.csv")

# Features (input)
X = data[["Difficulty", "PastMarks"]]

# Target (output)
y = data["StudyHours"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Function to predict study hours
def predict_hours(difficulty, marks):
    prediction = model.predict([[difficulty, marks]])
    return round(prediction[0], 2)