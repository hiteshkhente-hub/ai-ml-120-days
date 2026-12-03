import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[500], [800], [1000], [1200], [1500]])
y = np.array([20, 32, 40, 48, 60])

# Create ML model
model = LinearRegression()

# Train model
model.fit(X, y)

# Make prediction
prediction = model.predict([[1800]])

print("Predicted house price:", prediction[0], "Lakhs")