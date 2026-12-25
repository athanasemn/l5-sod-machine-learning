import pandas as pd
import matplotlib.pyplot as plt

# Load processed dataset
df = pd.read_csv("data/processed/student_performance.csv")

# Count Pass and Fail students
result_counts = df["result"].value_counts()

# Create bar chart
plt.figure(figsize=(7, 5))
result_counts.plot(kind="bar")

# Add chart information
plt.title("Student Academic Performance")
plt.xlabel("Result")
plt.ylabel("Number of Students")
plt.xticks(rotation=0)

# Display chart
plt.tight_layout()
plt.savefig("reports/pass_fail_chart.png")
plt.show()


# SECOND CHART: Distribution of final grades

plt.figure(figsize=(7, 5))

plt.hist(df["G3"], bins=10, edgecolor="black")

plt.title("Distribution of Students' Final Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("reports/grade_distribution.png")
plt.show()



# THIRD CHART: Study time vs final grades

plt.figure(figsize=(7, 5))

plt.scatter(
    df["studytime"],
    df["G3"],
    alpha=0.7
)

plt.title("Relationship Between Study Time and Final Grades")
plt.xlabel("Study Time (Weekly Category)")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()
plt.savefig("reports/studytime_vs_grades.png")
plt.show()