#8.1	Take a string and display its length.
"""string = input("Enter a string: ")
print("Length of the string is:", len(string))"""

#8.2	Convert a string into uppercase and lowercase.
"""string = input("Enter a string: ")
print("Uppercase:", string.upper())
print("Lowercase:", string.lower())"""

#8.3	Reverse a string.
"""string = input("Enter a string: ")
print("Reverse:", string[::-1]) # [::-1] is a slicing technique that reverses the string."""



#8.4	Check whether a string is a palindrome.

text = input("Enter a string: ")
# Reversing the string
reverse = ""
for i in text:
    reverse = i + reverse
# Checking palindrome
if text == reverse:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

#8.5	Count vowels and consonants in a string.
"""string = input("Enter a string: ")
vowels = 0
consonants = 0
for i in string:
    if i in "aeiouAEIOU":
        vowels += 1
    else:
        consonants += 1
print("Vowels:", vowels)
print("Consonants:", consonants)"""

#8.6	Count the number of words in a sentence.
"""sentence = input("Enter a sentence: ")
words = sentence.split() #.split() method splits the sentence into a list of words based on whitespace.
print("Number of words:", len(words)) # len() function returns the number of elements in a list.
"""
#8.7	Replace a particular word in a sentence.

sentence = input("Enter a sentence: ")
# Taking the word to replace
old_word = input("Enter the word you want to replace: ")
new_word = input("Enter the new word: ") #Taking the new word
result = sentence.replace(old_word, new_word) # Replacing the old word 
# Displaying the updated sentence
print("Updated sentence:", result)

#8.8	Check whether a given character exists in a string.
"""character = input("Enter a character: ")
string = input("Enter a string: ")
if character in string:
    print("Character exists in the string")
else:
    print("Character does not exist in the string")
"""

