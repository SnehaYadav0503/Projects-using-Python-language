#Student Result Data Validator
Student_Name = input("Enter your name: ")
try:
    Roll_number = int(input("Enter your roll number: "))
    if Roll_number <= 0:
        print("Invalid roll number!")
        exit()

    print("Enter Marks between 0-100")
    Marks1 =float(input("Enter marks of subject 1: "))
    Marks2 =float(input("Enter marks of subject 2: "))
    Marks3 =float(input("Enter marks of subject 3: "))
    Marks4 =float(input("Enter marks of subject 4: "))
    Marks5 =float(input("Enter marks of subject 5: "))

    marks = [Marks1,Marks2,Marks3,Marks4,Marks5]

    if any(mark < 0 or mark >100 for mark in marks):
            print("Invalid marks! Marks must be between 0-100.")

    else:
        attendence = float(input("Enter attendence percentage: "))

        if attendence < 0 or attendence >100:
            print("Invalid attendence percentage!")
        else:
            Total_marks = sum(marks)
            average_marks = Total_marks/5
            percentage = (Total_marks * 100)/500
                
            print("-----------Student Result----------")
            print(f"Name: {Student_Name}")
            print(f"Roll number:{Roll_number}")
            print("Total Marks = ",Total_marks)
            print("Average Marks = ",average_marks)
            print(f"Percentage = {percentage: .2f}%")

            if attendence >= 75:
                    print("Attendence status: Eligible.")
            else:
                 print("Attendence status: Not eligible.")

except ValueError:
    print("Invalid innput! Please enter a valid numeric value.")



 
    

