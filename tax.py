print("TAX CALCULATOR\n")

# Display tax rules
print("TAX INFORMATION")
print("0 to $18,200 — no tax (0%)")
print("$18,201 to $45,000 — 19% on amount over $18,200")
print("$45,001 to $120,000 — 32.5% on amount over $45,000, plus previous tax")
print("Over $120,000 — 37% on amount over $120,000, plus previous tax\n")

# asking for the salary
salary = float(input("Enter your salary: $"))

# tax bracket
bracket_1 = 18200
bracket_2=45000
bracket_3=120000

#validating input
if salary>=0:
#calculating tax 
    if salary<=bracket_1:
        tax = 0;
    
    elif salary<=bracket_2:
        tax = (salary-bracket_1)*0.19;
    
    elif salary<=bracket_3:
        tax= bracket_2*0.19 +(salary-bracket_2)*0.325
    
    else:
        tax1 = bracket_2*0.19
        tax2 = (bracket_3 - bracket_2) * 0.325 
        tax3 = (salary-bracket_3)*0.37
        tax = tax1 + tax2 + tax3

    #calculating net salary
    net_salary = salary-tax

    #printing the tax and net salary
    print(f"Your total tax is: ${tax:.2f}")
    print(f"After tax your total income is: ${net_salary:.2f}")
else:
    print("INVALID")
    print("-" * 30 )
