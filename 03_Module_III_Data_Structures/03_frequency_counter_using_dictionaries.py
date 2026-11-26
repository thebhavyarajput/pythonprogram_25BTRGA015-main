PUNCTUATION_CHARS = ("!", ".", ",", ";", ":", "?", "(", ")", "-", "\"", "'")
VOWELS = {"a", "e", "i", "o", "u"}


def clean_and_split(raw_text):
    normalized = raw_text.strip().lower()
    for mark in PUNCTUATION_CHARS:
        normalized = normalized.replace(mark, " ")
    return normalized.split()


def count_word_frequencies(words):
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts


def count_char_frequencies(raw_text):
    char_counts = {}
    for ch in raw_text.lower():
        if ch.isalnum():
            char_counts[ch] = char_counts.get(ch, 0) + 1
    return char_counts


sample_text = input("Enter a sentence or paragraph to analyze:\n")
word_list = clean_and_split(sample_text)

if not word_list:
    print("No valid words entered.")
else:
    word_freq = count_word_frequencies(word_list)
    char_freq = count_char_frequencies(sample_text)

    repeated_words = {w: c for w, c in word_freq.items() if c > 1}
    unique_words_set = set(word_list)
    present_vowels = set(sample_text.lower()) & VOWELS

    sorted_words = sorted(word_freq.items(), key=lambda pair: (-pair[1], pair[0]))
    top_five_words = sorted_words[:5]

    print(f"\nTotal Words      : {len(word_list)}")
    print(f"Unique Words     : {len(unique_words_set)}")
    print(f"Vowels Present   : {sorted(present_vowels)}")

    print("\nWord Frequency Table:")
    for word, count in sorted_words:
        print(f"  {word:<15} : {count}")

    print("\nTop Frequent Words (up to 5):")
    for rank, (word, count) in enumerate(top_five_words, start=1):
        print(f"  {rank}. {word} ({count})")

    print(f"\nRepeated Words Dictionary: {repeated_words}")

    print("\nCharacter Frequency Summary:")
    for char, count in sorted(char_freq.items()):
        print(f"  '{char}': {count}", end="  ")
    print()
