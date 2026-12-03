import matplotlib.pyplot as plt
import random


# Part 1: Line Plot (Study Trends Over Time)

weeks = [1, 2, 3, 4, 5, 6, 7, 8]
avg_study_hours = [5, 6, 4, 7, 10, 12, 15, 18]

plt.figure(figsize=(8, 5))
plt.plot(weeks, avg_study_hours, color='purple', marker='o')
plt.title("Average Weekly Study Hours")
plt.xlabel("Week")
plt.ylabel("Hours")
plt.show()


# Part 2: Scatter Plot (Study Hours vs. Exam Score)

# Generate 30 random study hours (between 2 and 20) and exam scores (between 50 and 100)
study_hours = [random.randint(2, 20) for _ in range(30)]
exam_scores = [random.randint(50, 100) for _ in range(30)]

plt.figure(figsize=(8, 5))
plt.scatter(study_hours, exam_scores, marker='^', color='teal', alpha=0.7)
plt.title("Study Hours vs. Exam Score")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.show()


# Part 3: Bar Chart (Performance by Assignment Category)

categories = ['Homework', 'Quizzes', 'Midterm', 'Project']
class_averages = [85, 78, 72, 88]

plt.figure(figsize=(8, 5))
plt.bar(categories, class_averages, color='coral')
plt.title("Performance by Assignment Category")
plt.xlabel("Category")
plt.ylabel("Average Score")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()




# Part 4: Histogram (Score Distribution)

scores = [random.randint(40, 100) for _ in range(100)]

plt.figure(figsize=(8, 5))
plt.hist(scores, bins=6, edgecolor='black', color='skyblue')
plt.title("Exam Score Distribution")
plt.xlabel("Score Range")
plt.ylabel("Number of Students")
plt.show()