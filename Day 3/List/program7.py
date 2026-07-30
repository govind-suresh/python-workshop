#7, Merge two lists and remove duplicates.

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
merged = list1 + list2
result = []

for num in merged:
    if num not in result:
        result.append(num)

print("Merged List:", result)
