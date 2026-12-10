#Justin Ventura 12/09/26
def get_int(prompt, low, high, error_msg):
    while True:
        try:
            val = int(input(prompt).strip())
            if low <= val <= high:
                return val
        except ValueError:
            pass
        print(error_msg)
def main():
    print("GROCERY LIST MANAGER")
    items = []

    while True:
        print("\n1. Add an item\n2. View the list\n3. Remove an item\n4. Exit")
        choice = get_int("Enter your choice: ",1,4,"Invalid menu selection. Please enter a number from 1 through 4.",)
        if choice == 1:
            name = input("Enter the grocery item: ").strip()
            if name:
                items.append(name)
                print(f"{name} was added to the grocery list.")
            else:
                print("Item name cannot be empty.")

        # View items numbered starting at 1
        elif choice == 2:
            if not items:
                print("The grocery list is currently empty.")
            else:
                print("\nGROCERY LIST")
                for i, item in enumerate(items, 1):
                    print(f"{i}. {item}")

        # Remove item by 1-based number after validating range
        elif choice == 3:
            if not items:
                print("The grocery list is empty. There are no items to remove.")
            else:
                print("\nGROCERY LIST")
                for i, item in enumerate(items, 1):
                    print(f"{i}. {item}")
                idx = get_int(
                    "Enter the number of the item to remove: ",
                    1,
                    len(items),
                    f"Invalid item number. Please enter a number from 1 through {len(items)}.",
                )
                print(f"{items.pop(idx - 1)} was removed from the grocery list.")

        # Exit condition
        elif choice == 4:
            print("Thank you for using the Grocery List Manager.")
            break


if __name__ == "__main__":
    main()