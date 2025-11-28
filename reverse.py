"""
str="hello i am abhijith"
str1=""
for i in str:
    str1=i+str1
print(str1) 
"""

str2 = "hello i am abhijith"
str1 = ""

# Split the string into words
words = str2.split()

for word in words:
    reversed_word = ""          # to store reversed letters
    for char in word:           # iterate through each character
        reversed_word = char + reversed_word  # prepend char
    str1 += reversed_word + " "  # add reversed word and a space

# Remove the trailing space
str1 = str1.rstrip()  #REMOVE TRAILING SPACE

print(str1)
# Output: "olleh i ma htijihba"