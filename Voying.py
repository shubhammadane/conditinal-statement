# Example: Eligibility Check
age = 17
citizen = "Indian"

if age >= 18:
    if citizen == "Indian":
        print("Eligible to Vote")
    else:
        print("Not eligible - citizenship issue")
else:
    print("Not eligible - underage")
