# Check whether an element exists in a tuple
values = (10, 20, 30, 40, 50)
search_value = int(input("Enter a number to search: "))

if search_value in values:
    print(search_value, "is present in the tuple.")
else:
    print(search_value, "is not present in the tuple.")
