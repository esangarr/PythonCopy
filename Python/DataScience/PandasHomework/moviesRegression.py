import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load the dataset using space separation and inspect the first 5 rows
df = pd.read_csv('movies_budget_revenue.txt', sep=' ')
print("First 5 rows of the dataset:")
print(df.head())

# Select independent variable (X) and dependent variable (y)
x_col, y_col = 'Rating', 'BoxOffice_M'
x_label = 'Movie Rating'

X = df[[x_col]]  # Must be 2D for scikit-learn
y = df[y_col]

# Split data into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train the LinearRegression model using only training data
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on the test set and calculate Mean Squared Error (MSE)
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"\nMean Squared Error (MSE): {mse:.2f}")

# Create scatter plot of actual data and overlay the red regression line
plt.figure(figsize=(8, 5))
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, model.predict(X), color='red', linewidth=2, label='Regression Line')

plt.xlabel(x_label)
plt.ylabel('Box Office Revenue ($ Millions)')
plt.title(f'{x_label} vs. Box Office Revenue')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()