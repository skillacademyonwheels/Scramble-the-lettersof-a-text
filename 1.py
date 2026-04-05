text = input("Enter string : ")

subsequences = []

for char in text:
	new_items = [char]

	for item in subsequences:
		new_items.append(item + char)

	subsequences.extend(new_items)

for item in subsequences:
	print(item)
