#creating a string manipulator
original_sentence=input("enter the original sentence:")
print("original sentence:",original_sentence)
#total characters with spaces
print(len(original_sentence))
#total characters without spaces
no_space=original_sentence.replace(" ","")
print(len(no_space))
#total words
words=original_sentence.split()
print(len(words))
#Uppercase of the sentence
Uppercase=original_sentence.upper()
print("Uppercase:",Uppercase)
#Lowercase of the sentence
Lowercase=original_sentence.lower()
print("lowercase:",Lowercase)
#title case of the sentence
title_case=original_sentence.title()
print("titlecase:",title_case)
#first word of the sentence
print(words[0])
#last word of the sentence
print(words[2])
#reverse of the sentence
print(original_sentence[::-1])
