#______________________________________Pattern Printer______________________________________
def right_triangle(rows):
    for i in range(1, rows + 1):
        print('*' * i)

def pyramid(rows):
    for i in range(1, rows + 1):
        print(' ' * (rows - i) + '*' * (2 * i - 1))

def reverse_triangle(rows):
    for i in range(rows, 0, -1):
        print('*' * i)

def number_pattern(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=' ')
        print()

while True:
    print("\nChoose a pattern to print:\n1. Right-angled triangle\n2. Pyramid\n3. Reverse triangle\n4. Number pattern\n5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Thank you for using Pattern Printer!")
        break

    rows = int(input("Enter number of rows: "))

    if choice == "1":
        right_triangle(rows)
    elif choice == "2":
        pyramid(rows)
    elif choice == "3":
        reverse_triangle(rows)
    elif choice == "4":
        number_pattern(rows)
    else:
        print("\033[91mInvalid choice. Please try again.\033[0m")





































