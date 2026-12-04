text = "Python programming is very interesting"

words = text.split()

longest = max(words, key=len)

print("Longest word:", longest)
print("Length:", len(longest))