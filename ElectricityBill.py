#Day - 02
'''
Q2. Smart Electricity Billing
Story:
Electricity bill is calculated:
• Units ≤100 → ₹5/unit
• 101–200 → ₹7/unit
• 200 → ₹10/unit
If bill > ₹2000 → 10% surcharge
Tag: Infosys 2022
Input:
Units = 250
Output:
Bill = 2750
Surcharge = 275
Total = 3025
'''

no_of_units = float(input("Units Spend :"))
bill = 0
fixed_charge = 50

if no_of_units <= 100:
    bill = fixed_charge + no_of_units*1.5
elif no_of_units <= 200:
    bill = fixed_charge + 100*1.5 + (no_of_units-100)*3.5
else:
    bill = fixed_charge + 100*1.5 + 100*3.5 + (no_of_units-200)*5

if bill > 2000:
    bill += bill * 0.1
print("Total Bill :",bill)