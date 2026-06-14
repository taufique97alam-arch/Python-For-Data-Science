import pandas as pd

FILE_NAME = "students.csv"

while True:

    print("""
=================================
 STUDENT MANAGEMENT SYSTEM
=================================
1. View Students
2. Add Student
3. Search Student
4. Update Marks
5. Delete Student
6. Exit
=================================
""")

    choice = input("Enter Choice: ")

    if choice == "1":

        df = pd.read_csv(FILE_NAME)
        print(df)

    elif choice == "2":

        df = pd.read_csv(FILE_NAME)

        student_id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))

        new_student = pd.DataFrame({
            "ID": [student_id],
            "Name": [name],
            "Course": [course],
            "Marks": [marks]
        })

        df = pd.concat(
            [df, new_student],
            ignore_index=True
        )

        df.to_csv(FILE_NAME, index=False)

        print("Student Added Successfully")

    elif choice == "3":

        df = pd.read_csv(FILE_NAME)

        name = input("Enter Name: ")

        result = df[
            df["Name"].str.lower() ==
            name.lower()
        ]

        print(result)

    elif choice == "4":

        df = pd.read_csv(FILE_NAME)

        name = input("Enter Name: ")
        marks = int(input("Enter New Marks: "))

        df.loc[
            df["Name"].str.lower() ==
            name.lower(),
            "Marks"
        ] = marks

        df.to_csv(FILE_NAME, index=False)

        print("Marks Updated")

    elif choice == "5":

        df = pd.read_csv(FILE_NAME)

        name = input("Enter Name: ")

        df = df[
            df["Name"].str.lower() !=
            name.lower()
        ]

        df.to_csv(FILE_NAME, index=False)

        print("Student Deleted")

    elif choice == "6":

        print("Program Closed")
        break

    else:

        print("Invalid Choice")