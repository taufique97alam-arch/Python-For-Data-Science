import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 200, 250, 300]

plt.figure(figsize=(8,5))

plt.plot(
    months,
    sales,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.grid(True)

plt.show()

# Bar chart example

students = ["Ali", "Sara", "John", "Rahul"]
marks = [80, 92, 75, 88]

plt.figure(figsize=(8,5))

plt.bar(students, marks)

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()

# Horizontal Bar Chart Example

skills = ["Python", "SQL", "Power BI", "Excel"]
votes = [95, 85, 70, 65]

plt.figure(figsize=(8,5))

plt.barh(skills, votes)

plt.title("Most Popular Skills")

plt.show()

# Pie Chart Example

courses = ["Python", "SQL", "Excel", "Power BI"]
students = [40, 25, 20, 15]

plt.figure(figsize=(8,8))

plt.pie(
    students,
    labels=courses,
    autopct="%1.1f%%"
)

plt.title("Course Distribution")

plt.show()

# Scatter Plot Example

study_hours = [1,2,3,4,5,6,7]
marks = [45,50,55,60,70,80,90]

plt.figure(figsize=(8,5))

plt.scatter(
    study_hours,
    marks,
    s=100
)

plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()

# Histogram Example

marks = [45,50,60,70,75,80,85,90,95,100]

plt.figure(figsize=(8,5))

plt.hist(
    marks,
    bins=5
)

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.show()

# Box Plot Example

salary = [
    25000,
    27000,
    30000,
    32000,
    35000,
    80000
]

plt.figure(figsize=(6,5))

plt.boxplot(salary)

plt.title("Salary Distribution")

plt.show()

# Area Chart Example

months = ["Jan","Feb","Mar","Apr","May"]
sales = [100,150,200,180,300]

plt.figure(figsize=(8,5))

plt.fill_between(months, sales)

plt.title("Area Chart of Sales")

plt.show()

# Multiple Line Chart Example

months = ["Jan","Feb","Mar","Apr"]

sales_2025 = [100,200,250,300]
sales_2026 = [150,220,280,350]

plt.plot(months, sales_2025, marker="o")
plt.plot(months, sales_2026, marker="o")

plt.title("Yearly Sales Comparison")

plt.legend(["2025","2026"])

plt.show()

# Stacked Bar Chart Example

months = ["Jan","Feb","Mar"]

online = [50,60,70]
offline = [30,40,50]

plt.bar(months, online)

plt.bar(
    months,
    offline,
    bottom=online
)

plt.title("Online vs Offline Sales")

plt.show()

# Heatmap Example
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "Python":[1,0.8,0.7],
    "SQL":[0.8,1,0.6],
    "Excel":[0.7,0.6,1]
})

sns.heatmap(
    data,
    annot=True
)

plt.title("Correlation Heatmap")

plt.show()


# Pair Plot Example
import seaborn as sns

iris = sns.load_dataset("iris")

sns.pairplot(iris)

plt.show()


# Count Plot Example

tips = sns.load_dataset("tips")

sns.countplot(
    x="day",
    data=tips
)

plt.title("Customer Count Per Day")

plt.show()


# Violin Plot Example

tips = sns.load_dataset("tips")

sns.violinplot(
    x="day",
    y="total_bill",
    data=tips
)

plt.show()


