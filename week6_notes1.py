lyst = ["monday", "tuesday", "wednesday", "thursday", "friday"]

print(lyst)
lyst[2] = "wacky wednesday"
print(lyst)

word = "apfle"
print(word)

#word[2] = "p"
#print(word)   doesn't work

#Mutable: Internal data can change (list)
#Immutable: Internal data cannot change (string)

word2 = "apple"
word2 += "s"

print(word2)

######
x = ["monday", "tuesday", "wednesday", "thursday", "friday"]
y = x
print(x)
print(y)

x[4] = "funday"
print(x)
print(y)
#########
x = "apple"
y = x
print(x)
print(y)

x += "s"
print(x)
print(y)

#a tuple is an immutable list. Tuples are created using () instead of [].

my_string = "Peter Piper picked a peck of pickled peppers"

def str_to_list(word):
    words = []
    found_word = ""
    for index in range(len(word)):
        if word[index] == " ":
            words.append(found_word)
            found_word = ""
        else:
            found_word += word[index]
    return words

print(str_to_list(my_string))

print(my_string.split(sep = " "))