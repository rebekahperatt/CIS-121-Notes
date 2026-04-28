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

def str_to_two_vowel(word):
    words = []
    built_word = ""
    vowel_count = 0
    for letter in word:
        if letter == " ":
            if vowel_count >= 2:
                words.append(built_word)
            vowel_count = 0
            built_word = ""
        else:
            built_word += letter
            if letter in "aeiou":
                vowel_count += 1
    if vowel_count >= 2:
        words.append(built_word)
    return words

print(str_to_two_vowel(my_string))


#dictionaries

phonebook = {"rebekah": 5076157205}
print(phonebook)

phonebook["marie"] = 1234567890
print(phonebook)

#looking up value in dictionary

print(phonebook["marie"])

for key in phonebook.keys():
    print(f"{key} -> {phonebook[key]}")


def letter_ct(word):
    letter_dict = {"a" : 0,"b" : 0,"c" : 0,"d" : 0,"e" : 0,"f" : 0,"g" : 0,"h" : 0,"i" : 0,"j" : 0,"k" : 0,"l" : 0,"m" : 0,"n" : 0,"o" : 0,"p" : 0,"q" : 0,"r" : 0,"s" : 0,"t" : 0,"u" : 0,"v" : 0,"w" : 0,"x" : 0,"y" : 0,"z" : 0,}
    for letter in word:
        letter_dict[letter] += 1
    return letter_dict

print(letter_ct("aaabbc"))

def letter_counter2(word):
    letter_dict = {}
    for letter in word:
        if letter in letter_dict:
            letter_dict[letter] = letter_dict[letter] + 1
        else:
            letter_dict[letter] = 1
    return letter_dict

print(letter_counter2("aaabbc"))

def word_count(data):
    list_data = data.split()
    word_dict = {}
    for word in list_data:
        if word in word_dict:
            word_dict[word] += 1
        else:
            word_dict[word] = 1
    return word_dict

x = word_count(my_string)
for key in x:
    print(f"{key}, {x[key]}")

