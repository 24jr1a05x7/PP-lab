Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> from collections import Counter

def can_form(word, given_word):
    word_count = Counter(word)
    given_count = Counter(given_word)
    
    for letter in word_count:
        if word_count[letter] > given_count.get(letter, 0):
            return False
    return True

def find_smaller_words(given_word, word_list):
    result = []
    for word in word_list:
        if can_form(word, given_word):
            result.append(word)
    return result

# Example word list (you can expand this)
word_list = ["at", "bat", "tab", "cat", "act", "tac", "a", "ab"]

given_word = input("Enter a word: ").lower()

smaller_words = find_smaller_words(given_word, word_list)

print("Possible smaller words:", smaller_words)
