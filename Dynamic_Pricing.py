#Day - 02
'''
Q12. Dynamic Pricing Engine
Story:
Price increases:
• Demand High → +20%
• Weekend → +10%
• Both → cumulative
Tag: Flipkart 2024
Input:
Base = 1000
Demand = High
Weekend = Yes
Output:
Final Price = 1320
'''

base = float(input("Base Price :"))
demand = input("Demand (High/Low) :")
weekend = input("Is it Weekend (Yes/No) :")

if demand == "High" and weekend == "Yes":
    base = base * 1.3
elif demand == "High":
    base = base * 1.2       
elif weekend == "Yes":
    base = base * 1.1   
print("Final Price : ", base)