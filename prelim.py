# ======================================================
# Student Grades Management System
# Prelim Exam - 2nd Year IT
# ======================================================

def get_price_category(price):
    if price < 50:
        return "Budget"
    elif 50 <= price <= 199:
        return "Mid-range"
    else:
        return "Premium"
    
def check_stock_level(stock):
    if stock >= 10:
        return "OK"
    else:
        return "LOW STOCK - Reorder needed"
    
def save_product(name, price, price_category, stock, stock_status):
    with open("H:\\python\\py\\inventory.txt", 'a') as file:
        file.write(f"Product Name: {name} \nPrice: {price} \nPrice Category: {price_category} \nStock: {stock} \nStock Status: {stock_status}\n")
        file.write("--------------------------------------------------\n")

while True:

    product_name = input("\nEnter product name: ").strip()
    price = float(input("Enter product price (in pesos): "))
    stock = int(input("Enter quantity in stock: "))

    price_category = get_price_category(price)
    stock_status = check_stock_level(stock)

    print("\nPrice Category:", price_category)
    print("Stock Status:", stock_status)
    print("Product saved to inventory!")

    save_product(product_name, price, price_category, stock, stock_status)

    choice = input("\nAdd another product? (yes/no): ").strip().lower()

    if choice != "yes" and choice != "y":
        print("\nInventory update complete. Goodbye!")
        break