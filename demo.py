# Step 1: Import libraries
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 2: Create sample dataset
# House size (sq ft)
X = np.array([500, 1000, 1500, 2000, 2500]).reshape(-1, 1)
# House price ($)
y = np.array([150000, 200000, 250000, 300000, 350000])

# Step 3: Train model
model = LinearRegression()
model.fit(X, y)

# Step 4: Make prediction
predicted = model.predict([[1800]])  # Predict price of 1800 sq ft house
print("Predicted price for 1800 sq ft house:", predicted[0])

# Step 5: Plot
plt.scatter(X, y, color="blue", label="Data points")
plt.plot(X, model.predict(X), color="red", label="Regression line")
plt.xlabel("House Size (sq ft)")
plt.ylabel("Price ($)")
plt.legend()
plt.show()

