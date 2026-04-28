#Day - 02
'''
Tier 3 (>9 LPA)
Q11. Fraud Transaction Detection
Story:
Transaction flagged if:
• Amount > ₹50,000 AND location mismatch
• OR >3 transactions in 1 min
Tag: Amazon 2024
Input:
Amount = 60000
LocationMatch = No
Transactions = 1
Output:
Fraud Detected
'''

amt = int(input("Enter a Amount :"))
loc = input("Enter a Location :")
trans = int(input("Enter a Transaction :"))
if (amt > 50000 and loc == "No") or trans > 3:
    print("Fraud Detected") 
else:
    print("Transaction Successful")

