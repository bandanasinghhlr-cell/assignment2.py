academic_score = float(input("enter academic score (%):"))
attendence = float(input("enetr attendance percentage (%):"))
extracurricular = input("participated in extracurricular activites ? (yes/no): ")

if(academic_score >= 70 and attendence >= 75 and extracurricular.lower() == "yes"):
    print("studnet is eligible for interview")
else:
    print("studnet is not eligible for interview")
    