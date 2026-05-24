print("===================================")
print("   STUDENT RESULT PREDICTION APP   ")
print("===================================")

name = input("Enter Student Name: ")

marks = int(input("Enter Student Marks: "))
attendance = int(input("Enter Attendance Percentage: "))
study_hours = int(input("Enter Daily Study Hours: "))

print("\nProcessing Prediction...\n")

if marks >= 40 and attendance >= 75 and study_hours >= 2:
    result = "PASS"
else:
    result = "FAIL"

print("===================================")
print("Student Name :", name)
print("Marks        :", marks)
print("Attendance   :", attendance, "%")
print("Study Hours  :", study_hours, "hours/day")
print("Final Result :", result)
print("===================================")

print("\nPrediction Completed Successfully")