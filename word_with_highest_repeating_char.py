s = input("Enter a sentence: ")
words = s.split()

max_word = ""
max_repeat = 0

for word in words:
    # Use set() to check each unique character in the word
    for ch in set(word):
        count = word.count(ch)
        if count > max_repeat:
            max_repeat = count
            max_word = word

print("Word with the highest repeated letters:", max_word)
