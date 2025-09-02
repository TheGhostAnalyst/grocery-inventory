# Grocery Store Inventory Management System

A simple **Python-based command-line application** to manage grocery store inventory using **shelve** for persistent storage.

This program allows you to **add items, view inventory, sell products, restock, and view sales history**. It’s perfect for small-scale store management or as a practice project for Python beginners.

---

## Features

* **Add Item**: Add new items to the inventory with quantity and price.
* **View Items**: Check the available stock and prices for a specific item.
* **Sell Item**: Sell items from the inventory, with automatic stock update and price feedback.
* **Restock Item**: Add more quantity to an existing item or add new items.
* **View Sales History**: See all items with their quantities and prices.
* **Persistent Storage**: Inventory is saved using Python’s `shelve` module, so data persists between runs.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/TheGhostAnalyst/grocery-inventory.git
```

2. Navigate to the project directory:

```bash
cd grocery-inventory
```

3. Run the program:

```bash
python3 grocery.py
```

---

## Usage

1. The program will display a menu:

```
Grocery Store Inventory Management
1. Add item
2. View items
3. Sell item
4. Restock item
5. View sales history
6. Exit
```

2. Enter a number (1-6) to choose an action.
3. Follow the prompts to **add, view, sell, or restock items**.
4. Inventory changes are saved automatically in `grocery.db`.

---

## Example Workflow

```text
Choose an option (1-6): 1
Enter item name: apple
Enter amount: 50
Enter price: 0.5
Added 50 of apple at price 0.5.

Choose an option (1-6): 3
Enter item name to sell: apple
Enter amount to sell: 10
Enter selling price: 0.5
Sold 10 of apple at the price of 0.5
```

---

## Dependencies

* Python 3.x
* No external libraries required (uses built-in `shelve` module)

---

## Contributing

1. Fork the repository
2. Create a branch (`git checkout -b feature-name`)
3. Make your changes
4. Commit (`git commit -m 'Add feature'`)
5. Push (`git push origin feature-name`)
6. Open a Pull Request

---

## License

This project is **MIT Licensed**. See `LICENSE` for details.

---

