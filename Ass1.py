"""
Task 1: Product Collections (Lists & Tuples)
1. Create a list named products containing at least 6 product names (strings).
2. Create a tuple named sample_product that stores (product_name, price, category)
for one product.
3. Print the 2nd and last product from the products list.
4. Append two new product names to products and then print the updated list.
Extra (optional): Convert sample_product into a list, change its price, and convert it back to
a tuple.
"""
print("Task1 Started")
products = ["Phone","Book","laptop","car","bike","cycle"]
sample_product = ("laptop",58000,"electonic")
print(products[1])
print(products[-1])
products.append("watch")
products.append("pen")
print(products)
print("Task1 Completed")


"""Task 2: Categories (Sets)
1. From your products list, create a set of categories called categories_set. (If product
names do not contain categories, create a short parallel list categories = [ .. ] with
matching length and use that.)
2. Demonstrate adding a new category to the set and show that duplicates are ignored.
3. Show how to check whether a category exists in the set (print a boolean result).
Extra (optional): Show how to get the total number of unique categories using a set.
"""
print("Task2 Started")
categories_set = {"electronic","paper","electronic","vechicle","vechicle","vechicle"}
print(type(categories_set))
print(categories_set)
categories_set.add("paper")
print(categories_set)
items = "electrical"
if items in categories_set:
    print("True")
else:
    print("False")   
print("Task2 Completed")


"""Task 3: Product Pricing (Dictionaries)
1. Create a dictionary price_dict where keys are product names and values are prices
(integers or floats). Include at least 6 entries.
2. Write small code blocks to:
Add a new product with price to price_dict.
Update the price of an existing product.
Remove a product by name (handle the case when the product does not exist).
3. Print the average price of all products (use only dictionary operations and basic
arithmetic).
Extra (optional): Print the product with both the maximum and minimum prices.
 """   
print("Task3 Started")
price_dict = {
    "phone":45000,
    "Book":400,
    "laptop":150000,
    "car":7000000,
    "bike":75000,
    "cycle":5000
}
price_dict.update ({"watch" : 500})
print(price_dict)
price_dict.update ({"watch" : 900})
print(price_dict)
price_dict.pop("watch")
print(price_dict)
a =list(price_dict.values())
print(type(a))
b=0
count=0
for i in a:
    b=b+i
    count+=1
print(b)
average = b / count
print(average)
e = sorted(a)
print(e[0])
print(e[-1])
print("Task3 Completed")

"""Task 4: Combined Operations
1. Using the products list and price_dict, create a list of tuples named catalog where
each tuple is (product_name, price, category).
2. From catalog, create a new dictionary category_to_products that maps each category
to a list of product names in that category.
3. Print all products that belong to the category that has the maximum number of
Products.
"""
print("Task4 Started")
products = ["Phone","Book","laptop","car","bike","cycle"]
categories = ["electronic","paper","electronic","vehicle","vehicle","vehicle"]
price_dict = {
    "Phone":45000,
    "Book":400,
    "laptop":150000,
    "car":7000000,
    "bike":75000,
    "cycle":5000
}

catalog = []

for product,category in zip(products, categories):
    catalog.append((product, price_dict[product], category))

print("Catalog:", catalog)
category_to_products = {}

for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []

    category_to_products[category].append(product)

print("Category to Products:", category_to_products)


max_category = max(category_to_products, key=lambda x: len(category_to_products[x]))

print("Category with maximum products:", max_category)

print("Products in that category:", category_to_products[max_category])
print("Task4 Completed")





























































































