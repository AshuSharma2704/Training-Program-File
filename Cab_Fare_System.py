#Day - 02
'''
Q7. Cab Fare System
Story:
Fare:
• First 5 km → ₹50/km
• Next 5 → ₹40/km
• Beyond → ₹30/km
Night → +20%
Tag: Uber 2023
Input:
Distance = 12
Night = Yes
Output:
Fare = 624
'''

distance = float(input("Distance Travelled :"))
night = input("Is it Night (Yes/No) :")
fare = 0
if distance <= 5:
    fare = distance * 50
elif distance <= 10:
    fare = 5 * 50 + (distance - 5) * 40
else:
    fare = 5 * 50 + 5 * 40 + (distance - 10) * 30
if night == "Yes":
    fare = fare * 1.2
print("Total Fare : ", fare)
