print("This program will use your input to create a right-angle triangle using asterisks (*).")
print(".")
print(".")
print(".")
print(".")
print(".")
print(".")
print(".")
n = int(input("Enter the number of rows for the triangle: "))

for i in range(n):
    for j in range(i + 1):
        print("*", end=" ")
    print()
