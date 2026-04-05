# Part 4: Data Visualization & Machine Learning
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("python-assignment-part4/students.csv")

# Task 1 — Data Exploration with Pandas
# 1.1 Print the first 5 rows using
print(df.head())

# 1.2 Print the shape (rows × columns) and the data type of each column
print(df.shape)
print(df.dtypes)

# 1.3 Print summary statistics
print(df.describe(include=[float,int]))

# 1.4 Print the count of students who passed and who failed
print(df['passed'].map({1: 'Passed', 0: 'Failed'}).value_counts())

# 1.5 Compute and print the average score per subject
subject_cols = ['math', 'science', 'english', 'history', 'pe']

print("Passing students average: ")
print(df[df['passed'] == 1][subject_cols].mean())

print("\nFailing students average: ")
print(df[df['passed'] == 0][subject_cols].mean())

# 1.6 print the student with the highest overall average across all 5 subjects
df['avg_score'] = df[subject_cols].mean(axis=1)

topper_student = df.loc[df['avg_score'].idxmax()]
print(topper_student['name'], topper_student['avg_score'])


# Task 2 — Data Visualization with Matplotlib

# 2.1 Bar Chart
df[subject_cols].mean().plot(kind='bar')
plt.title("Average score per subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.savefig("python-assignment-part4/plot1_bar.png")
plt.show()

# 2.2 Histogram
df['math'].plot(kind='hist', bins=5, edgecolor='black', rwidth=0.9)
mean_value = df['math'].mean()

plt.axvline(mean_value, linestyle = 'dashed')
plt.title("Math score distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.savefig("python-assignment-part4/plot2_hist.png")
plt.show()

# 2.3 Scatter Plot
plt.scatter(df[df['passed']==1]['study_hours_per_day'], df[df['passed']==1]['avg_score'], label='Pass')
plt.scatter(df[df['passed']==0]['study_hours_per_day'], df[df['passed']==0]['avg_score'], label='Fail')

plt.xlabel("Study Hours")
plt.ylabel("Avg Score")
plt.title("Study Hours vs Average Score")
plt.legend()
plt.savefig("python-assignment-part4/plot3_scatter.png")
plt.show()

# 2.4 Box Plot
pass_attendance = df[df['passed']==1]['attendance_pct'].tolist()
fail_attendance = df[df['passed']==0]['attendance_pct'].tolist()

plt.boxplot([pass_attendance, fail_attendance], label=['Pass', 'Fail'])
plt.title("Attendance distribution")
plt.xlabel("Result")
plt.ylabel("Attendance %")
plt.savefig("python-assignment-part4/plot4_box.png")
plt.show()


# 2.5 Line Plot
plt.plot(df['name'], df['math'], label='Math', marker='o')
plt.plot(df['name'], df['science'], label='Science', marker='o')

plt.xticks(rotation=45)
plt.legend()
plt.title("Math & Science Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.savefig("python-assignment-part4/plot5_line.png")
plt.show()


# Task 3 — Data Visualization with Seaborn

# Seaborn bar plot
plt.subplot(1, 2, 1)
sns.barplot(data=df, x='passed', y='math')

plt.subplot(1, 2, 2)
sns.barplot(data=df, x='passed', y='science')

plt.tight_layout()
plt.savefig("python-assignment-part4/sns_bar.png")
plt.show()

# Seaborn scatter plot
sns.regplot(data=df[df['passed']==1], x='attendance_pct', y='avg_score', label='Pass')
sns.regplot(data=df[df['passed']==0], x='attendance_pct', y='avg_score', label='Fail')

plt.legend()
plt.savefig("python-assignment-part4/sns_scatter.png")
plt.show()

# Seaborn vs Matplotlib
# Seaborn makes visualization easier and cleaner with less code.
# It automatically handles style and grouping
# Matplotlib requires more manual work but gives more control


# Task 4 — Machine Learning with scikit-learn

# Step 1 — Prepare Data
X = df[['math', 'science', 'english', 'history', 'pe', 'attendance_pct', 'study_hours_per_day']]
y = df['passed']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step 2 — Train a Model
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

train_accuracy = model.score(X_train_scaled, y_train)
print("Training Accuracy: ", train_accuracy)

# Step 3 — Evaluate the Model
y_pred = model.predict(X_test_scaled)
# Print test accuracy
print("Test Accuracy: ", accuracy_score(y_test, y_pred))

# Print each names, Actual vs Pred
names = df.loc[X_test.index, 'name']
print(names)
for i in range(len(names)):
    print(names.iloc[i], 
          "Actual: ", y_test.iloc[i],
          "Pred: ", y_pred[i],
          "✅" if y_test.iloc[i] == y_pred[i] else "❌")

# Step 4 — Feature Importance
coeff = model.coef_[0]

importance = pd.DataFrame({
    'feature': X.columns,
    'coef': coeff
})

importance['abs_coef'] = abs(importance['coef'])
importance = importance.sort_values(by='abs_coef', ascending=False)
print(importance)

# Plot horizontal bar chart
colors = ['green' if c>0 else 'red' for c in importance['coef']]

plt.barh(importance['feature'], importance['coef'], color=colors)
plt.title("Feature Importance")
plt.xlabel("Coefficient")
plt.ylabel("Feature")
plt.savefig("python-assignment-part4/feature_importance.png")
plt.show()

# Step 5 — Predict for a New Student
new_student = [[75, 70, 68, 65, 80, 82, 3.2]]  # order must match feature columns
new_student_scaled = scaler.transform(new_student)

prediction = model.predict(new_student_scaled)
probability = model.predict_proba(new_student_scaled)

print("Prediction: ", "Pass" if prediction[0] == 1 else "Fail")
print("Probability: ", probability)