# removing items from a list 
my_best_foods = [ 'rice', 'beans', 'soup', 'amala', 'ewedu', 'pounded yam', 'fufu']
# Remove beans from the list
my_best_foods.remove('beans')
print( my_best_foods)  # output: [ 'rice', 'soup', 'amala', 'ewedu', 'pounded yam', 'fufu']


# pop the last item from the list
my_best_foods.pop()  # This will remove 'fufu'
print(my_best_foods)  # output: [ 'rice', 'soup', 'amala', 'ewedu', 'pounded yam']

# pop the first item from the list
my_best_foods.pop(0)  # This will remove 'rice'
# pop the second item from the list
my_best_foods.pop(1)  # This will remove 'soup'
# pop the third item from the list
my_best_foods.pop(2)  # This will remove 'ewedu'
print(my_best_foods)  # output: [ 'amala', 'pounded yam']



# new list of my best foods
New_best_foods = ['jollof rice', 'fried rice', 'spaghetti', 'macaroni']
# Add the new list to the existing list
my_best_foods.extend(New_best_foods)
print(my_best_foods)  # output: [ 'amala', 'pounded yam', 'jollof rice', 'fried rice', 'spaghetti', 'macaroni']

# remove new_best_foods from the list
for food in New_best_foods:
    my_best_foods.remove(food)
    print(my_best_foods)  # output: [ 'amala', 'pounded yam']

    # clear the list
my_best_foods.clear()  #    
print(my_best_foods) #
print(New_best_foods)


New_best_foods.clear()
print(New_best_foods) # 
