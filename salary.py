#salary calculation
base_salary=50000
bonus=5000
tax_rate=10/100
other_charge=2000
gross_salary=base_salary+bonus
tax=gross_salary*tax_rate
net_salary=gross_salary-tax-other_charge
print("gross salary=",gross_salary)
print("tax amaount=",tax)
print("net salary=",net_salary)
