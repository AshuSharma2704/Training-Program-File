#Day - 02
# Patterns Program

# Pattern 1
'''
*
* *
* * *
* * * *
'''
n = 4
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*", end=" ")
    print()

# Pattern 2
'''
*
***
*****
*******
'''
n = 4
for i in range(1,n+1):
    for j in range(1,2*i):
        print("*", end=" ")
    print()

# Pattern 3
'''1
   1 2
   1 2 3
   1 2 3 4
'''
n=4
for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

# Pattern 4
'''
A
A B
A B C
A B C D
'''
n=4
for i in range(1,5):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

# Pattern 5
'''
    *
  * *
* * *
'''
n=5
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")
    for k in range(1,i+1):
        print("*",end=" ")
    print()

# Pattern 6
'''
    *
   * *
  * * *
 * * * *
'''
n=5
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")
    for k in range(1,2*i):
        print("*",end=" ")
    print()

# Pattern 7
'''
  * * * *
   * * *
    * *
     *
'''
n=5
for i in range(1,n+1):
    for j in range(1,i):
        print(" ",end=" ")
    for k in range(1,2*(n-i)+1):
        print("*",end=" ")
    print()

# Pattern 8
# make a diamond pattern using * in two parts
'''
    *
   * *
  * * *
   * *
    *
'''
n = 4
for i in range (1,2*n):
    if i<=n:
        for k in range(1,n-i+1):
            print(" ",end="")
        for j in range (1,2*i):
            print("*",end="")
    else:
        for k in range(1,i-n+1):
            print(" ",end="")
        for j in range(1,2*(2*n-i)):
            print("*",end="")
    print()

