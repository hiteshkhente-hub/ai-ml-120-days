
# Day 01 - First Machine Learning Model

from sklearn.linear_model import LinearRegression

# 1. Training data
hours = [[1], [2], [3], [4], [5],[6]]
marks = [12,23,36,45,59,69]

# 2. Create the model
model = LinearRegression()

# 3. Train the model
model.fit(hours, marks)

# 4. Make a prediction
prediction = model.predict([[7]])

# 5. Display the result
print("Study Hours:", 7)
print("Predicted Marks:", prediction[0])
