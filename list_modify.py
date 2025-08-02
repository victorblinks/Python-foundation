fruits = ['apple', 'banana', 'cherry']

# Add watermelon to the end of the list
#fruits.append("watermelon")
#print (fruits) # Output: ['apple', 'banana', 'cherry', 'watermelon']

liontech_students = ['Nick', 'Queen', 'yanick', 'Victor']
# add Elvis to the end of the list 
liontech_students.append('Elvis')
print(liontech_students) # Output: ['Nick', 'Queen', 'yanick', 'Victor', 'Elvis']

# INSERTING ELEMENTS INTO A LIST
# insert Bertrand at index 0 to th list called liontech_students
liontech_students.insert(0, 'Bertrand')
print(liontech_students) # Output: ['Bertrand', 'Nick', 'Queen', 'yanick', 'Victor', 'Elvis']

# insert Jonathan at index 2 the list called liontech_students
liontech_students.insert(2, 'Jonathan')
print(liontech_students) # Output: ['Bertrand', 'Nick', 'Jonathan', 'Queen', 'yanick', 'Victor', 'Elvis']

extended_students = ['John', 'Doe', 'Jane']
# Extend the liontech_students list with extended_students
liontech_students.extend(extended_students)
print(liontech_students) # Output: ['Bertrand', 'Nick', 'Jonathan', 'Queen', 'yanick', 'Victor', 'Elvis', 'John', 'Doe', 'Jane']

# Removing elements from a list
# Remove 'yanick' from the liontech_students list
liontech_students.remove('yanick')
print(liontech_students) # Output: ['Bertrand', 'Nick', 'Jonathan', 'Queen', 'Victor', 'Elvis', 'John', 'Doe', 'Jane']
