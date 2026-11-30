# Remove a key, display all pairs, and check whether a key exists
student = {"name": "Aman", "age": 18, "course": "Python"}

key_to_remove = "age"
student.pop(key_to_remove, None)
print("After removing age:", student)

print("All key-value pairs:")
for key, value in student.items():
    print(key, ":", value)

search_key = "name"
if search_key in student:
    print(search_key, "exists in the dictionary.")
else:
    print(search_key, "does not exist in the dictionary.")
