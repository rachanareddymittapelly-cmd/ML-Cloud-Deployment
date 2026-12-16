
from sklearn.linear_model import LinearRegression
import numpy as np

# Training data
hours = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
marks = np.array([20, 30, 40, 50, 60, 70, 80, 90])

# Train model
model = LinearRegression()
model.fit(hours, marks)

def predict_marks(study_hours):
    prediction = model.predict([[study_hours]])
    return round(prediction[0], 2)
