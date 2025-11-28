#increasing traingle pattern
print("increasing traingle pattern")
n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()

print("\n")
print("decreasing traingle pattern")
#decreasing traingle pattern
n=5
for i in range(n):
    for j in range(i,n):
        print("*",end=" ")
    print()

print("\n")
#right-aligned inverted triangle of stars.
print("right-aligned inverted triangle of stars.")
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print("\n")
#Prints a right-aligned triangle of stars
print("right-aligned triangle of stars")
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()
print("\n")
    #pyramid pattern
print("pyramid pattern")
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()
print("\n")
#inverted pyramid pattern
print
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print("*",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print("\n")
#diamond pattern
print
n=5
for i in range(n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print("*",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print("\n")
