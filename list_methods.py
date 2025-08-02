# LIST METHODS 
# Script lists all methods in a given python module.
numbers = [3,3,5,63,43,5.5,7,7,7,7,7,7,3,5,3,86,334,44]
# the list of even numbers
numbers.sort()
print('sorted even numbers:',numbers)

#reverse the list
numbers = [5,4,5,3,5,5,5,67,7,8,5,566,776,886,8887,87]
numbers.reverse()
print('reversed sorted numbers', numbers)

# copied numbers 
copied_numbers = numbers.copy()
print('The copied numbers are :', copied_numbers)

# count the number of occurrance of 5
count_of_5 = numbers.count(5)
print('count of 5 in the list of numbers is :', count_of_5)
