
import pandas as pd
import matplotlib.pyplot as plt

# Load employee data
df = pd.read_csv("employees.csv")

# 1. Bar chart: Average salary per department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="skyblue")

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
plt.bar_label(bars, fmt="%.2f")

plt.tight_layout()
plt.show()


# 2. Histogram: Salary distribution
plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, color="orange", edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()


# 3. Scatter plot: ID vs Salary by Department
plt.figure(figsize=(8, 5))

for department in df["department"].unique():
    dept_data = df[df["department"] == department]

    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.show()


# 4. Line chart: Monthly sales
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linestyle="-"
)

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)
plt.tight_layout()
plt.show()




