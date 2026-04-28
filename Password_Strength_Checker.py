#Day - 02
'''
Q9. Password Strength Checker
Story:
Password must have:
• ≥8 chars
• 1 digit
• 1 uppercase
• 1 special char
Else show missing criteria
Tag: Tech Mahindra 2024
Input:
Password = Abc123
Output:
Weak Password: Missing special character, length < 8
'''

password = input("Enter a password :")
#Ashu@1234
hasUpper = False
hasDigit = False
hasSymbol = False
hasLen = len(password)>= 8
for i in password:
    if i.isupper():
        hasUpper = True
    elif i.isdigit():
        hasDigit = True
    elif i.islower():
        hasLower = True
    else:
        hasSymbol = True

if hasSymbol and hasDigit and hasUpper and hasLen :
    print("Strong")
else:
    print("Weak")