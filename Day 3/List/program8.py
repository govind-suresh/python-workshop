#8, Rotate a list to the right by k positions.

numbers = [1, 2, 3, 4, 5]
k = 2
k = k % len(numbers)

rotated = numbers[-k:] + numbers[:-k]

print("Rotated List:", rotated)