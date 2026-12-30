expenses = []

try:
    with open("expenses.txt", "r") as file:
        for line in file:
            name, amount = line.strip().split(",")
            expenses.append((name, float(amount)))
except FileNotFoundError:
    pass

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Choose option (1-4): ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Amount: "))
        expenses.append((name, amount))
        with open("expenses.txt", "a") as file:
            file.write(f"{name},{amount}\n")
        print("Expense added!")

    elif choice == "2":
        if not expenses:
            print("No expenses yet.")
        else:
            for name, amount in expenses:
                print(f"{name}: Rs.{amount}")

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print(f"Total Expense: Rs.{total}")

    elif choice == "4":
        print("Bye!")
        break

    else:
        print("Wrong option, try again.") 