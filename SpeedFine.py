#Day - 02
'''
#Tier 1 (<5 LPA)
Q1. Traffic Fine System
Story:
A smart traffic system tracks overspeeding vehicles. If speed > 80 → fine ₹500. If >100 → ₹1000.
If repeated violation → double fine.
Tag: TCS NQT 2023
Input:
Speed = 105
Repeated = Yes
Output:
Fine = 2000
'''
speed = int(input("Speed :"))
repeated = int(input("Repeated(yes/no) :"))

if speed>100:
    if repeated == "yes":
       fine = 1000*2
    else:
        fine = 1000
elif speed >80:
    if repeated == "yes":
       fine = 500*2
    else:
        fine = 500

print("Fine :",fine)