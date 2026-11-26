print("====Employee WAGE calculator====")
name = input("Enter employee name:")
Daily_wage = float("Enter daily wage:Rs.")
working_days = int(input("Enter number of working days:"))
total_wages = daily_wage*working_days
bonus = 200
final_wage = total_wages+bonus
print("\n===Employee payment details===")
print("Employee name",name)
print("Daily wage",Daily_wage)
print("working days",working_days)
print("Additional amount",bonus)
print("final wages payable:Rs.",final_wage)
