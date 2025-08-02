# Lets learn how to add or update a dictionary in python
products_details = {'product_name': 'Laptop', 'price': 1500 , 'quantity': 5, 'product_id': 101}
print(products_details)

# add a new product called cars
products_details['cars'] = 'Toyota'
products_details ['price'] = 9800
# Print the updated dictionary
#print(products_details)

# update the quantity of the product
products_details['quantity'] = 15
# print the updated dictionary
#print(products_details)

# How to remove a key-value pair from a dictionary
# method = del = delete
del products_details['product_id'] # removes the product_id key-value pair
#print(products_details)

# pop = remove and return the value of a specified key
removed_products = products_details.pop('cars')
#print(removed_products)

 # print the lenth of the dictionary 
print(len(products_details)) 