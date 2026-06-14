# Pandas DataFrame Example

import pandas as pd

data = {
    "Name": ["Ali", "Sara", "John"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

print("Student Data")
print(df)

print("\nFirst Two Rows")
print(df.head(2))

print("\nAverage Marks")
print(df["Marks"].mean())

# Create CSV using Pandas

import pandas as pd

students = {
    "ID": [1, 2, 3, 4],
    "Name": ["Taufique", "Ali", "Sara", "John"],
    "Course": ["Data Science", "Python", "SQL", "Power BI"],
    "Marks": [85, 90, 88, 92]
}

df = pd.DataFrame(students)

print("DataFrame Created")
print(df)

df.to_csv("students.csv", index=False)

print("\nCSV File Saved Successfully")

# Read CSV File

import pandas as pd

df = pd.read_csv("students.csv")

print("Student Records")
print("-" * 50)

print(df)

print("\nShape of Dataset")
print(df.shape)

print("\nColumn Names")
print(df.columns.tolist())

# Dataset Information

import pandas as pd

df = pd.read_csv("students.csv")

print("Dataset Information")
print("-" * 50)

print(df.info())

print("\nStatistical Summary")
print(df.describe())

# Selecting Columns

import pandas as pd

df = pd.read_csv("students.csv")

print("Names Only")
print(df["Name"])

print("\nName and Marks")
print(df[["Name", "Marks"]])

# Filter Students with Marks > 85

import pandas as pd

df = pd.read_csv("students.csv")

high_scorers = df[df["Marks"] > 85]

print("Students Scoring Above 85")
print(high_scorers)

# Add Grade Column

import pandas as pd

df = pd.read_csv("students.csv")

df["Grade"] = ["B", "A", "A", "A+"]

print(df)

df.to_csv("students.csv", index=False)

# Add New Student

import pandas as pd

df = pd.read_csv("students.csv")

new_student = pd.DataFrame({
    "ID": [5],
    "Name": ["Rahul"],
    "Course": ["Excel"],
    "Marks": [87]
})

df = pd.concat([df, new_student], ignore_index=True)

print(df)

df.to_csv("students.csv", index=False)

# Search Student by Name

import pandas as pd

df = pd.read_csv("students.csv")

student_name = input("Enter Student Name: ")

result = df[
    df["Name"].str.lower() ==
    student_name.lower()
]

if not result.empty:
    print("\nStudent Found")
    print(result)
else:
    print("Student Not Found")

    # Update Student Marks

import pandas as pd

df = pd.read_csv("students.csv")

student_name = input("Enter Student Name: ")
new_marks = int(input("Enter New Marks: "))

df.loc[
    df["Name"].str.lower() == student_name.lower(),
    "Marks"
] = new_marks

print(df)

df.to_csv("students.csv", index=False)

print("\nMarks Updated Successfully")

# Delete Student

import pandas as pd

df = pd.read_csv("students.csv")

student_name = input("Enter Student Name to Delete: ")

df = df[
    df["Name"].str.lower() !=
    student_name.lower()
]

print(df)

df.to_csv("students.csv", index=False)

print("\nStudent Deleted Successfully")

# Sort Students

import pandas as pd

df = pd.read_csv("students.csv")

sorted_df = df.sort_values(
    by="Marks",
    ascending=False
)

print(sorted_df)

# Top Performer

import pandas as pd

df = pd.read_csv("students.csv")

top_student = df.loc[df["Marks"].idxmax()]

print("Top Performer")
print("-" * 40)

print(top_student)

# Average Marks

import pandas as pd

df = pd.read_csv("students.csv")

average_marks = df["Marks"].mean()

print("Average Marks:", average_marks)

print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

# Handling Missing Values

import pandas as pd

df = pd.read_csv("students.csv")

print("Missing Values")
print(df.isnull().sum())

df.fillna("Not Available", inplace=True)

print("\nAfter Filling Missing Values")
print(df)