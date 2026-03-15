"""Task 1 - Basic Function: Price After Discount
Write a function apply_discount(price, discount_percent) that:
1. Returns the price after discount.
2. If discount_percent is missing, apply a default discount of 5%.
3. Test the function with:
4. apply_discount(1000, 10)
5. apply_discount(500) # uses default discount
Extra (optional): Add a condition inside the function to ensure discount never exceeds 60%.
"""

print("Task1 Started")
def apply_discount(price, discount_percent=5):
    a = price * discount_percent/100
    b = price - a
    return b

rev = apply_discount(1000, 10)
print(rev)

c = apply_discount(500)
print(c)

print("Task1 completed")

"""Task 2 - Recursive Function: Factorial Utility
Create a recursive function factorial(n) that:
1. Returns the factorial of n.
2. Handles two edge cases: n == 0 and n == 1.
3. Prints an error message if n is negative.
Test with:
factorial(5)
factorial(0)
factorial(-3)
"""

print("Task2 Started")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    elif n < 0:
        print("Error Message")
        return None

    else:
        return n * factorial(n - 1)   
    
sri = factorial(5)
print(sri)

Zero = factorial(0)
print(Zero)

negative = factorial(-3)
print(negative)


print("Task2 completed")     


"""Task 3 - Lambda Function: GST Calculator
Create a lambda function gst that returns price after adding 18% GST.
Example:
gst = lambda price: price + (0.18 * price)
print(gst(100)) # should return 118
Extra (optional): Create another lambda to compute final price after GST + discount
together.
"""
print("Task3 Started")
gst = lambda price : price + (0.18 * price)
print(gst(100))

price = lambda price,discount : (price + 0.18 * price) - (discount/100 * price)
print(price(1000,5))
print("Task3 completed")

"""Task 4 - Using map(): Apply GST to List of Prices
Given:
prices = [100, 250, 400, 1200, 50]
Use map() with your gst lambda to generate a new list prices_with_gst.
Print both lists:
Original prices
Prices after GST
"""
print("Task4 started")
prices = [100, 250, 400, 1200, 50]
gst  = lambda price : price + (0.18 * price)
prices_with_gst = list(map(gst, prices))
print(prices)
print(prices_with_gst)

print("task4 completed")






"""Task 5 - Using filter(): Filter Expensive Products
Given the list:
prices = [100, 250, 400, 1200, 50, 2000, 850]
Use filter() to:
1. Create a list of prices greater than 500.
2. Create another list of prices less than or equal to 500.
Print both lists.
"""

print("Task5 Started")
prices = [100, 250, 400, 1200, 50, 2000, 850]
greater_than_500 = list(filter(lambda price: price > 500, prices))
smaller_or_equal_500 = list(filter(lambda price: price <= 500, prices))
print(greater_than_500)
print(smaller_or_equal_500)
print("Task5 completed")


"""Task 6 - Combined Utility Function
Write a function process_prices(prices) that:
1. Takes a list of prices.
2. Uses map() + lambda to apply 10% discount to all prices.
3. Uses filter() to keep only discounted prices that are above 300.
4. Returns both lists:
discounted_prices
filtered_prices
Test with:
process_prices([100, 500, 900, 50, 750])
"""
print("Task6 Started")
def process_prices(prices):
    
    discounted_prices = list(map(lambda p: p * 0.9, prices))
    
    filtered_prices = list(filter(lambda p: p > 300, discounted_prices))
    
    return discounted_prices, filtered_prices

discount, filter = process_prices([100, 500, 900, 50, 750])

print("Discounted prices:", discount)
print("Filtered prices (>300):", filter)
print("Task6 completed")


"""Task 7 - Mini Problem: Menu Using Functions
Create the following three small functions:
1. add_price(prices_list, price) -> adds price to the list.
2. get_average_price(prices_list) -+ returns average price.
3. get_max_price(prices_list) -> returns the maximum price.
Then create a simple menu:
1 - Add price
2 -> Show average price
3 - Show highest price
q - Quit
Use only loops + function calls (no OOP).
"""

print("Task7 started")

def add_price(prices_list, price):
    prices_list.append(price)


def get_average_price(prices_list):
    if len(prices_list) == 0:
        return 0
    return sum(prices_list) / len(prices_list)

def get_max_price(prices_list):
    if len(prices_list) == 0:
        return None
    return max(prices_list)

prices = []

while True:
    print("Menu")
    print("1 - Add price")
    print("2 - Show average price")
    print("3 - Show highest price")
    print("q - Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        price = float(input("Enter price: "))
        add_price(prices, price)
        print("Price added.")

    elif choice == "2":
        avg = get_average_price(prices)
        print("Average price:", avg)

    elif choice == "3":
        highest = get_max_price(prices)
        print("Highest price:", highest)

    elif choice == "q":
        print("Program ended.")
        break

    else:
        print("Invalid option. Try again.")