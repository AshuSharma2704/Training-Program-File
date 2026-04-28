#Day - 02
'''
Tier 2 :
Q6. ATM Withdrawal Logic
Story:
Withdraw only if:
• Balance ≥ amount
• Minimum balance ₹1000 maintained
Else show reason
Tag: Accenture 2024
Input:
Balance = 5000
Withdraw = 4500
Output:
Transaction Failed: Minimum balance violation
'''

balance = int(input("Balance : "))
withdraw = int(input("Withdraw : "))

if withdraw > (balance - 1000):
    print("Transaction Failed : Minimum balance voilation")
else :
    balance -= withdraw
    print("Transaction successful. Remaining balance : ", balance) 
