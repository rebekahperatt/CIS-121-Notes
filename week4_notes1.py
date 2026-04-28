
#number = 1
#while True:
#    print(number)
#    number += 1

#while number <= 10:
#    print(number)
#    number += 1

#while number <= 10:
#    if number % 2 == 0:
#        print(number)
#    number += 1
'''
user_value = float(input("Your number: "))
number = 5

while number <= user_value:
    if number % 2 == 1:
        print(number)
    number += 1
'''

total = 0
#user_input = input("Enter a number or type q to exit: ")
done = False

while not done:
    user_input = input("Enter a number or type q to exit: ")
    if user_input != "q":
        total += float(user_input)
    else:
        done = True

print(total)

number = 1
while number <= 50:
    if number % 2 == 0:
        if number % 3 == 0:
            number += 1
            continue
        print(number)
    number += 1