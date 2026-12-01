# BubbleSort
# Sorting elements

numbers = [2, 3, 5, 1, 2, 4, 8]

numbers_length = len(numbers)
print(range(numbers_length))

for i in range(numbers_length):
    swapped = False

    for j in range(0, numbers_length - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
            swapped = True
    if not swapped:
        break

print(numbers)