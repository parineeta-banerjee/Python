# 8. Counting Words in a Sentence
# Problem: Given a sentence, use split() to break it into words and print the total number of words.

sentence = input("Enter a sentence: ")
words = sentence.split()
print("Total words =", len(words))