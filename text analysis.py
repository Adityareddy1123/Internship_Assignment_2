#creating text analysis functions
# Text Analysis Functions

# Function to count words
def count_words(text):
    words = text.split()
    return len(words)

# Function to count vowels
def count_vowels(text):
    count = 0
    for ch in text:
        if ch.lower() in "aeiou":
            count += 1
    return count

# Function to count consonants
def count_consonants(text):
    count = 0
    for ch in text:
        if ch.isalpha() and ch.lower() not in "aeiou":
            count += 1
    return count

# Function to reverse text
def reverse_text(text):
    return text[::-1]

# Function to check palindrome
def is_palindrome(text):
    temp = text.replace(" ","").lower()
    if temp == temp[::-1]:
        return True
    else:
        return False

# Function to remove vowels
def remove_vowels(text):
    new_text = ""
    for ch in text:
        if ch.lower() not in "aeiou":
            new_text += ch
    return new_text

# Function to find word frequency
def word_frequency(text):
    words = text.lower().split()
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq

# Function to find longest word
def longest_word(text):
    words = text.split()
    long_word = words[0]
    for word in words:
        if len(word) > len(long_word):
            long_word = word
    return long_word

# Main function to analyze text
def analyze_text(text):

    print("=== TEXT ANALYSIS ===")

    print("Words:", count_words(text))
    print("Vowels:", count_vowels(text))
    print("Consonants:", count_consonants(text))
    print("Reversed:", reverse_text(text))

    if is_palindrome(text):
        print("Palindrome: Yes")
    else:
        print("Palindrome: No")

    print("Without vowels:", remove_vowels(text))

    lw = longest_word(text)
    print("Longest word:", lw, "(",len(lw),"letters )")

    freq = word_frequency(text)
    print("Word Frequency:")
    for key in freq:
        print(key,":",freq[key])

# Taking input from user
text = input("Enter text: ")

# Calling main function
analyze_text(text)