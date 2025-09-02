"""1. Add item
2. View items
3. Sell item
4. Restock item
5. View sales history
6. Exit
"""
import shelve

def addItem(item, amount, price):
    with shelve.open('grocery.db', writeback=True) as db:
        if item in db:
            db[item].append({'Amount': amount, 'Price': price})
        else:
            db[item] = [{'Amount': amount, 'Price': price}]

def viewItem(item):
    with shelve.open('grocery.db') as db:
        if item in db:
            for entry in db[item]:
                print(f"Amount: {entry['Amount']}\nPrice: {entry['Price']}\n")
        else:
            print(f"No record found for {item}")


def sellItem(item, amount, price):
    with shelve.open('grocery.db', writeback=True) as db:
        if item not in db:
            print(f"No record found for {item}")
            return

        # Track if sale was successful
        sold = False

        for entry in db[item]:
            if entry['Amount'] >= amount:
                entry['Amount'] -= amount
                sold = True  # mark that we sold

                # Print appropriate price message
                if entry['Price'] < price:
                    print(f"Sold {amount} of {item} at a discount price of {entry['Price']} (target price: {price})")
                elif entry['Price'] == price:
                    print(f"Sold {amount} of {item} at the price of {entry['Price']}")
                else:  # entry['Price'] > price
                    print(f"Sold {amount} of {item} at a higher price of {entry['Price']} (target price: {price})")
                break  # stop after selling from this entry

        if not sold:
            print(f"Not enough stock to sell {amount} of {item}.")


def restockItem(item, amount, price):
    with shelve.open('grocery.db', writeback=True) as db:
        if item in db:
            db[item].append({'Amount': amount, 'Price': price})
            print(f"Restocked {amount} of {item} at price {price}.")
        else:
            print(f"No record found for {item}, adding new item.")
            db[item] = [{'Amount': amount, 'Price': price}]

def viewSalesHistory():
    with shelve.open('grocery.db') as db:
        for item in db:
            print(f"Item: {item}")
            for entry in db[item]:
                print(f"Amount: {entry['Amount']}, Price: {entry['Price']}")
            print('-----------------------')

while True:
    try:
        choice = int(input("""\nGrocery Store Inventory Management
1. Add item
2. View items
3. Sell item
4. Restock item
5. View sales history
6. Exit
Choose an option (1-6)====== """))
        if choice == 1:
            item = input("Enter item name: ").lower()
            amount = int(input("Enter amount: "))
            price = float(input("Enter price: "))
            addItem(item, amount, price)
            print(f"Added {amount} of {item} at price {price}.")
        elif choice == 2:
            item = input("Enter item name to view: ").lower()
            viewItem(item)
        elif choice == 3:
            item = input("Enter item name to sell: ").lower()
            amount = int(input("Enter amount to sell: "))
            price = float(input("Enter selling price: "))
            sellItem(item, amount, price)
        elif choice == 4:
            item = input("Enter item name to restock: ").lower()
            amount = int(input("Enter amount to restock: "))
            price = float(input("Enter restock price: "))
            restockItem(item, amount, price)
        elif choice == 5:
            viewSalesHistory()
        elif choice == 6:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 6.")
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
    except KeyboardInterrupt:
        print("\nExiting the program.")
        break
