'''
usernumber = input("Number or q to exit: ")
total = 0

while usernumber != "q":
    total += int(usernumber)
    usernumber = input("Number or q to exit: ")

print(f"Total: {total}")
'''

def string_to_list_vowel(word):
    words = []
    words_2 = []
    built_word = ""
    vowel_count = 0
    for letter in word:
        if letter == " ":
            words.append(built_word)
            built_word = ""
        else:
            built_word += letter
    for item in words:
        if letter in item == "a" or letter in item == "e" or letter in item == "i" or letter in item == "o" or letter in item == "u":
            vowel_count += 1
        if vowel_count >= 2:
            words_2.append(item)
    return words_2

my_word = "peter parker picked a peck of pickled peppers"
print(string_to_list_vowel(my_word))