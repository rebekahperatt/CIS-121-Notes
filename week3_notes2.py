'''
Truthy and Falsy:
Falsy: False, "", [] (empty things), evaluates the same as False.
Truthy: True, "word", [1,2,3] (full things), evaluates the same as True.
'''

'''
standards_met = float(input("Standards met: "))

if standards_met < 35:
    grade = "F"
elif (standards_met >= 35) and (standards_met < 40):
    grade = "D"
elif (standards_met >= 40) and (standards_met < 43):
    grade = "C"
elif (standards_met >= 43) and (standards_met < 45):
    grade = "C+"
elif (standards_met >= 45) and (standards_met < 47):
    grade = "B-"
elif (standards_met >= 47) and (standards_met < 49):
    grade = "B"
elif (standards_met >= 49) and (standards_met < 51):
    grade = "B+"
elif (standards_met >= 51) and (standards_met < 53):
    grade = "A-"
elif (standards_met >= 53) and (standards_met < 57):
    grade = "A"
else:
    grade = "A+"

print(f"Your grade is: {grade}")
'''

standards_met = float(input("Standards met: "))
outcome_zero = float(input("Outcomes with zero for every standard: "))
pass_num = float(input("Pass number: "))

if standards_met < 35 or outcome_zero > 3:
    grade = "F"
elif (standards_met >= 35) and (standards_met < 40):
    grade = "D"
elif (standards_met >= 40) and (standards_met < 43):
    grade = "C"
elif (standards_met >= 43) and (standards_met < 45):
    if outcome_zero <= 0:
        grade = "C+"
    else:
        grade = "C"
elif (standards_met >= 45) and (standards_met < 47):
    if outcome_zero <= 0:
        grade = "B-"
    else:
        grade = "C+"
elif (standards_met >= 47) and (standards_met < 49):
    if outcome_zero <= 0:
        grade = "B"
    else:
        grade = "B-"
elif (standards_met >= 49) and (standards_met < 51):
    if outcome_zero <= 0:
        grade = "B+"
    else:
        grade = "B"
elif (standards_met >= 51) and (standards_met < 53):
    grade = "A-"
elif (standards_met >= 53) and (standards_met < 57):
    grade = "A"
else:
    if pass_num >= (57 * 0.5):
        grade = "A+"
    else:
        grade = "A"

print(f"Your grade is: {grade}")

print("A" + "B")