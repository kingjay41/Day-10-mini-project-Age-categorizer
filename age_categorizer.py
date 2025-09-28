name = input("enter your name: " )
age = int(input("enter your age: "))
if 0 <= age <= 12:
	category ="child"
elif 13 <= 19:
	category = "Teen"
elif 20 <= 59:
	category ="Adult"
else:
	category = "Senior"
print(f"\nname: {name}")
print(f"age: {age}")
print(f"category: {category}")
