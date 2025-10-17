# File name
filename = "ai para.txt "

# Dictionary to store word counts
word_count = {}

# Read the file
with open (filename, "r") as e:
    for line in e:
        words = line.strip().split()  # split line into words
        for word in words:
            word = word.lower().strip(".,!?;:()\"'")  # remove punctuation, lowercase
            word_count[word] = word_count.get(word, 0) + 1

# Display words in alphabetical order
for word in sorted(word_count):
    print(f"{word}: {word_count[word]}")
