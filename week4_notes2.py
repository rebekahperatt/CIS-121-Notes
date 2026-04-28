#for loops

#odd numbers 5 - user input value
uservalue = int(input("Number: "))
for number in range(5,uservalue+1,2):
    print(number)

#even numbers 1 - 10
for number in range(1,11):
    if number % 2 == 0:
        print(number)

for number in range(2,11,2):
    print(number)

#sum of user entered values until user enters q
import math
total = 0
for number in range(0,50):
    usernumber = input("enter a number or q to quit: ")
    if usernumber == "q":
        break
    else:
        total += int(usernumber)

print(total)
#better with while loop

#strings
word = "hello world"

print(word[2:8]) #index position

for letter in word:
    print(letter)
