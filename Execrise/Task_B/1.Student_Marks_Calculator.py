name = input("Enter the Name of Student : ")

marks_maths = int(input("Enter the subject mark_maths : "))
marks_SS = int(input("Enter the subject mark_SS : "))
marks_Sci = int(input("Enter the subject mark_Sci : "))
marks_Hindi = int(input("Enter the subject mark_Hindi : "))
marks_Gujarati = int(input("Enter the subject mark_Gujarati : "))

# formula
# percentage = total_obtained / total_maximum * 100

obtained_subjects = marks_Gujarati + marks_Hindi + marks_Sci + marks_SS + marks_maths
total_maxi_marks = 500
percentage = (obtained_subjects / total_maxi_marks) * 100


if (
    marks_maths < 35
    or marks_SS < 35
    or marks_Sci < 35
    or marks_Hindi < 35
    or marks_Gujarati < 35
):
    result = "Fail"
    Grade = "F (Failed in one or more subjects)"
else:
    result = "Pass"
    match percentage:
        case p if p >= 90:
            Grade = "A+"
        case p if p >= 80:
            Grade = "A"
        case p if p >= 70:
            Grade = "B"
        case p if p >= 60:
            Grade = "C"
        case p if p >= 50:
            Grade = "D"
        case p if p >= 40:
            Grade = "Needs to Improvement"
        case _:  
            Grade = "F"

print("\n")
print(f"Name       : {name}")
print(f"Result     : {result}")
print(f"Total Mark : {obtained_subjects} / 500")
print(f"Percentage : {percentage}%")
print(f"Grade      : {Grade}")
print("\n")