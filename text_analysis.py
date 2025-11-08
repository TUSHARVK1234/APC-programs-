# Get the paragraph from the user
text = input("Enter a paragraph: ")

# --- 1. Count total words ---
words = text.split()
print("Total number of words:", len(words))

# --- 2. Count frequency of each word ---
word_freq = {}
for word in words:
    word = word.lower()  # ignore case
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("\nWord frequencies:")
for word, count in word_freq.items():
    print(word, ":", count)

# --- 3. Find top 3 most frequent words ---
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
print("\nTop 3 most frequent words:")
for word, count in sorted_words[:3]:
    print(word, ":", count)

# --- 4. Count vowels in the whole text ---
vowels = "aeiouAEIOU"
vowel_count = 0
for char in text:
    if char in vowels:
        vowel_count += 1

print("\nNumber of vowels in the text:", vowel_count)
