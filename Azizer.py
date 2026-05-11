#Small Business Sales Calculator
# SDG 8: Helps market traders in Freetown track daily income

TAX_RATE = 0.15  # Constant: Sierra Leone GST is 15%


def add_item():
    """Function 1: Gets item details and returns item total"""
    str(input("Enter item name: "))
    price = float(input("Enter price Le: "))  # Float data type
    qty = int(input("Enter quantity: "))  # Int data type

    if qty <= 0 or price < 0:  # Decision structure: if/else
        print("Error: Price and qty must be positive")
        return 0
    else:
        item_total = price * qty
        return item_total


def print_receipt(sales_list, customer_name):
    """Function 2: Calculates total and prints formatted receipt"""
    print("\n--- Freetown Market Receipt ---")
    print(f"Customer: {customer_name}")

    subtotal = 0
    for sale in sales_list:  # Loop: iteration
        subtotal += sale

    tax = subtotal * TAX_RATE
    total = subtotal + tax

    print(f"Subtotal: Le {subtotal:.2f}")
    print(f"Tax 15%:  Le {tax:.2f}")
    print(f"TOTAL:    Le {total:.2f}")  # Formatted output
    print("-----------------------------")


# Main Program Starts Here
print("=== Small Business Sales Calculator ===")
customer = input("Enter customer name: ")

all_sales = []  # List to store multiple records

while True:  # Loop: allows multiple records
    sale_amount = add_item()
    if sale_amount > 0:
        all_sales.append(sale_amount)

    again = input("Add another item? y/n: ")
    if again.lower() == 'n':  # Decision structure
        break

print_receipt(all_sales, customer)  # Call function 2
