import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# ==========================================
# PART 1: EXPLORE THE DATA
# ==========================================

df = pd.read_csv('study_habits.tsv', sep='\t')

print("--- First 8 Rows ---")
print(df.head(8))
print("\n--- Last 8 Rows ---")
print(df.tail(8))

print("\n--- Shape ---")
print(df.shape)
print("\n--- Info ---")
df.info()
print("\n--- Describe ---")
print(df.describe())

print(f"\nRows: {df.shape[0]}, Columns: {df.shape[1]}")

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
categorical_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()
print(f"Numeric columns: {numeric_cols}")
print(f"Categorical columns: {categorical_cols}")

print(f"Average exam_score: {df['exam_score'].mean():.2f}")
print(f"Average study_hours_per_week: {df['study_hours_per_week'].mean():.2f}")


# ==========================================
# PART 2: MISSING DATA
# ==========================================

print("\n--- Missing Values per Column ---")
print(df.isna().sum())

print(f"\nTotal missing values: {df.isna().sum().sum()}")

df['main_subject'] = df['main_subject'].fillna("Undeclared")
print(f"Missing values in 'main_subject' after fillna: {df['main_subject'].isna().sum()}")


# ==========================================
# PART 3: VISUALIZATION
# ==========================================

plt.figure(figsize=(6, 4))
plt.hist(df['exam_score'], bins=8, color='skyblue', edgecolor='black')
plt.title('Distribution of Exam Scores')
plt.xlabel('Exam Score')
plt.ylabel('Frequency')
plt.show()

plt.figure(figsize=(6, 4))
plt.hist(df['study_hours_per_week'], bins=6, color='salmon', edgecolor='black')
plt.title('Distribution of Weekly Study Hours')
plt.xlabel('Study Hours per Week')
plt.ylabel('Frequency')
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(df['study_hours_per_week'], df['exam_score'], color='blue')
plt.title('Study Hours per Week vs. Exam Score')
plt.xlabel('Study Hours per Week')
plt.ylabel('Exam Score')
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(df['sleep_hours_per_night'], df['stress_level_1_10'], color='green')
plt.title('Sleep Hours per Night vs. Stress Level')
plt.xlabel('Sleep Hours per Night')
plt.ylabel('Stress Level (1-10)')
plt.show()


# ==========================================
# PART 4: SIMPLE LINEAR REGRESSION
# ==========================================

X_simple = df[['study_hours_per_week']]
y = df['exam_score']

X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(
    X_simple, y, test_size=0.2, random_state=42
)

model_simple = LinearRegression()
model_simple.fit(X_train_s, y_train_s)

slope_s = model_simple.coef_[0]
intercept_s = model_simple.intercept_
print("\n--- Simple Linear Regression ---")
print(f"Slope: {slope_s:.4f}")
print(f"Intercept: {intercept_s:.4f}")

print(f"Equation: exam_score = {slope_s:.4f} * study_hours_per_week + {intercept_s:.4f}")

y_pred_s = model_simple.predict(X_test_s)
mse_s = mean_squared_error(y_test_s, y_pred_s)
r2_s = r2_score(y_test_s, y_pred_s)
print(f"Test MSE: {mse_s:.4f}")
print(f"Test R^2: {r2_s:.4f}")

plt.figure(figsize=(7, 5))
plt.scatter(X_train_s, y_train_s, color='blue', label='Training Data')
plt.scatter(X_test_s, y_test_s, color='red', label='Test Data')

x_range = np.linspace(X_simple.min(), X_simple.max(), 100).reshape(-1, 1)
plt.plot(x_range, model_simple.predict(x_range), color='black', linewidth=2, label='Regression Line')

plt.title('Simple Linear Regression: Study Hours vs. Exam Score')
plt.xlabel('Study Hours per Week')
plt.ylabel('Exam Score')
plt.legend()
plt.show()


# ==========================================
# PART 5: MULTIPLE LINEAR REGRESSION
# ==========================================

X_multi = df[['study_hours_per_week', 'sleep_hours_per_night']]
y = df['exam_score']

X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(
    X_multi, y, test_size=0.2, random_state=42
)

model_multi = LinearRegression()
model_multi.fit(X_train_m, y_train_m)

print("\n--- Multiple Linear Regression ---")
for col, coef in zip(X_multi.columns, model_multi.coef_):
    print(f"Slope ({col}): {coef:.4f}")
print(f"Intercept: {model_multi.intercept_:.4f}")

y_pred_m = model_multi.predict(X_test_m)
mse_m = mean_squared_error(y_test_m, y_pred_m)
r2_m = r2_score(y_test_m, y_pred_m)
print(f"Test MSE: {mse_m:.4f}")
print(f"Test R^2: {r2_m:.4f}")

plt.figure(figsize=(6, 6))
plt.scatter(y_test_m, y_pred_m, color='purple', label='Test Predictions')

min_val = min(y_test_m.min(), y_pred_m.min())
max_val = max(y_test_m.max(), y_pred_m.max())
plt.plot([min_val, max_val], [min_val, max_val], 'k--', label='Perfect fit')

plt.title('Actual vs. Predicted Exam Scores (Multiple Regression)')
plt.xlabel('Actual Exam Score (Test Set)')
plt.ylabel('Predicted Exam Score')
plt.legend()
plt.show()