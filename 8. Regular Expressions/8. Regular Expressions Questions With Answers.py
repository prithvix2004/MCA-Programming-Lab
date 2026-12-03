#8. Regular Expressions (CO5)
#8 (a) Write a Python program that matches a word at the beginning of a string.
import re

string = "Python is a programming language"
word = "Python"

pattern = r"^" + word

if re.match(pattern, string):
    print("Word found at the beginning of the string")
else:
    print("Word not found at the beginning of the string")

#8 (b) Write a Python function to find and return all numbers/digits present in a given sentence.
import re

def find_numbers(sentence):
    numbers = re.findall(r'\d+', sentence)
    return numbers

sentence = "I have 2 bikes and 3 cars with 15000 km mileage."

result = find_numbers(sentence)

print("Numbers found:", result)

#8 (c) Write a Python program to check if a string matches a pattern that has an a followed by zero or more b’s.
import re

def check_pattern(string):
    pattern = r'^ab*$'

    if re.match(pattern, string):
        print("Pattern matched")
    else:
        print("Pattern not matched")

string = input("Enter a string: ")

check_pattern(string)