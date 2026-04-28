def my_func(number):
    number += 2
    number *= 4
    return number

result1 = my_func(10)
result2 = my_func(result1)
print(result2)

print(my_func(my_func(10)))

def times_two (numbers):
    numbers *= 2
    return numbers

print(3**times_two(2))

def squared (numberss):
    numberss **= 2
    return numberss

print(squared(squared(3)))

result = 5

for value in range (0,10):
    result = times_two(result)

print(result)

def product(num1, num2):
    result = num1 * num2
    return result

lyst = ["apple", "banana", 3, False, 4.5, "grapes"]

print(lyst[1], lyst[4], lyst[3])
print(lyst[2:5])

print(lyst[5][3])

for element in lyst:
    print(element)

lyst.insert(1, 12)
print(lyst)
