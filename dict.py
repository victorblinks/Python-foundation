# Dictionaries
empty_dict = {}
print(empty_dict)

countries = ("USA", "CANADA", "SOUTH AFRICA") # List of countries
# Dictionary with strings as a key value
string_dict = {'name': 'Alice', 'city': 'new york'}
print(string_dict)

# mix of strings and lists as key value pair
mixed_dict = {'countries': countries, 'population': [557, 7448,6774]}
print(mixed_dict) 

students_details = {'name': 'Eze', 'nationality': 'Nigeria', 'Age': 24}
# name: Eze
# Nationality: Nigeria
# Age: 24
 # Access dictionary values
print(students_details['name'])

print(students_details.get('Age'))