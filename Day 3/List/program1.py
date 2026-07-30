#1,Create a list of 10 numbers and print the largest number.

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 67, 11]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)
