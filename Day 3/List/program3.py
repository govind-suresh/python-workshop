#3,Count how many even and odd numbers are in a list.

numbers = [12, 7, 9, 14, 20, 31, 18, 5]
even = 0
odd = 0

for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)
