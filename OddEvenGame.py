#Day - 02
'''
Q5. Odd-Even Game
Story:
Game checks numbers till 0 is entered. Count odd & even numbers.
Tag: Cognizant 2023
Input:
2 3 4 5 0
Output:
Even = 2
Odd = 2
'''

num = int(input("Enter a no. : "))
even,odd = 0,0
while(num):
    if num%2 == 0:
        even += 1
    else:
        odd += 1

    num = int(input("Enter No. : "))

print("Even Count ",even)
print("Odd Count ",odd)