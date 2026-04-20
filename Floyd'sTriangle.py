print("This program will use your input to create Floyd's triangle using numbers.")

rows = int(input("Enter the number of rows for your Floyd's triangle: "))
number = 1
print("Floyd's triangle: ")

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end= " ")
        number = number + 1
    print()


