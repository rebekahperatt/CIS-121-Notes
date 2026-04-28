
#try:
    #block of code
    #this will attempt code and if there's an error send it to the except block
#except ValueError:
#    print("Value error")
#except NameError:
#    print("Name error")
    #etc

print("Enter a number. I will divide 10 by that number and output the result.")
#user_input = input("Your number here: ")
done = False
while done == False:
    try:
        user_input = input("Your number here: ")
        number = int(user_input)
        result = 10/number
        print(result)
        done = True
    except ValueError:
        print("Input an integer.")
        user_input = input("Your number here: ")
    except ZeroDivisionError:
        print("Input a non-zero number.")
        user_input = input("Your number here: ")