"""Task 1: Discount Rules (if / elif / else)
1. Write a program that reads an integer order_amount from the user using input().
2. Apply the following discount rules and print the final amount:
o order_amount >= 2000 -> 15% discount
o 1500 <= order_amount < 2000 -> 10% discount
o 1000 <= order_amount < 1500 - 7% discount
o otherwise -> 0% discount
3. Ensure you convert input to a number and handle the case when the input is non-
numeric by displaying an error message and exiting the program.
Extra (optional): Add tax (fixed 5%) after discount and print subtotal, tax, and final total (still
within conditionals and basic arithmetic).
"""


try:
    order_amount = int(input("Enter order amount: "))
    if order_amount >= 2000:
        discount_rate = 0.15
    elif 1500 <= order_amount < 2000:
        discount_rate = 0.10
    elif 1000 <= order_amount < 1500:
        discount_rate = 0.07
    else:
        discount_rate = 0.0
    discount = order_amount * discount_rate
    subtotal = order_amount - discount
    tax= 0.05*subtotal
    total = tax + subtotal

    print(order_amount)
    print(discount)
    print(subtotal)
    print(total)
except ValueError:
    print("Error: Please enter a valid numeric value for order amount.")

print("Task1 completed")

"""Task 2: Process Multiple Orders (for loop)
1. Given a list of order amounts: orders = [1200, 2500, 800, 1750, 3000], use a for loop
to apply the discount rules from Task 1 to each order and print a summary table
showing: order_amount -> discount% -> final_amount.
2. Also compute and print the total revenue after discounts.
Extra (optional): Print the number of orders that received a discount (discount > 0).
"""

print("task 2 started")
orders = [1200, 2500, 800, 1750, 3000]

total_revenue = 0
discount_count = 0
print("Order Amount -> Discount % -> Final Amount")
for order in orders:
    
    if order >= 2000:
        discount = 15
    elif order >= 1500:
        discount = 10
    elif order >= 1000:
        discount = 7
    else:
        discount = 0

    discount_amount = order * discount / 100
    final_amount = order - discount_amount

    print(order, "->", discount, "% ->", final_amount)

    total_revenue += final_amount

    if discount > 0:
        discount_count += 1

print(total_revenue)
print(discount_count)    


"""Task 3: User Menu (while loop + break/continue)
1. Implement a simple while-loop driven menu that keeps asking the user to choose an
action until they press q to quit.
Menu options:
1 - Add order amount to a running list (use input())
2 - Show all orders and totals after applying discounts
q - Quit
2. Use continue to re-show the menu after invalid input and break to exit on q.
Constraints: Keep the loop logic simple and use only lists and loops (no functions required).
""" 
print("Task3 started")
orders = []

while True:
    print("\nMenu")
    print("1 - Add order amount")
    print("2 - Show all orders with discounts")
    print("q - Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = int(input("Enter order amount: "))
        orders.append(amount)
        print("Order added!")

    elif choice == "2":
        total_revenue = 0

        print("\nOrder  Discount  Final Amount")

        for order in orders:
            if order >= 2000:
                discount = 15
            elif order >= 1500:
                discount = 10
            elif order >= 1000:
                discount = 7
            else:
                discount = 0

            final_amount = order - (order * discount / 100)
            total_revenue += final_amount

            print(order, "->", str(discount) + "%", "->", final_amount)

        print("Total Revenue:", total_revenue)

    elif choice == "q":
        print("Exiting program...")
        break

    else:
        print("Invalid option. Try again.")
        continue
    print("Task3 completed")



    """Task 5: Loop Control with Conditions (break & continue)
1. Given a list of daily sales: daily = [200, 150, 0, 400, 50, -1, 300], iterate through it with
a for loop and:
If a day's value is -1, treat it as corrupted data and break the loop (stop
processing).
If a day's value is 0, treat it as a day with no sales and continue (skip adding to
revenue).
For valid positive sales, add to total_sales and print the running total.
2. Print the final total after the loop completes (or stops due to corrupted data).
    """
    print("task 5 started")
    daily = [200, 150, 0, 400, 50, -1, 300]

total_sales = 0

for day in daily:

    if day == -1:
        print("Corrupted data found. Stopping processing.")
        break

    if day == 0:
        print("No sales today. Skipping.")
        continue

    total_sales += day
    print("Running Total:", total_sales)

print("Final Total Sales:", total_sales)

print("task5 completed")