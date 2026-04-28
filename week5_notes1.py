'''
count = 0
word = input("Word:")
for letter in word:
    count += 1
print(count)

#len() reports length reports the length of an object.

print(len(word))

for index in range(0, len(word)):
    print(index, word[index])

word_1 = input("Word: ")
word_2 = input("Word: ")
word_3 = input("Word: ")
count_1 = 0
count_2 = 0
count_3 = 0
for letter in word_1:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        count_1 += 1
    else:
        count_1 += 0

for letter in word_2:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        count_2 += 1
    else:
        count_2 += 0

for letter in word_3:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        count_3 += 1
    else:
        count_3 += 0

print(f"Vowels in '{word_1}': {count_1}")
print(f"Vowels in '{word_2}': {count_2}")
print(f"Vowels in '{word_3}': {count_3}")
'''

def vowel_ct(word):
    count_0 = 0
    for letter in word:
        if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
            count_0 += 1
        else:
            count_0 += 0
    print(f"Vowels in {word}: {count_0}")

user_word = input("Word: ")
vowel_ct(user_word)

