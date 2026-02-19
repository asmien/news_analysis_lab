# Summative Lab: Analyze a News Article
# This script performs different text analysis tasks on a news article.


import string


# -------------------------------
# Count specific word occurrences
# -------------------------------
def count_specific_word(text, search_word):
    # I convert everything to lowercase so the count is case-insensitive
    text = text.lower()
    search_word = search_word.lower()

    # Remove punctuation to avoid mismatches like "word."
    for char in string.punctuation:
        text = text.replace(char, "")

    words = text.split()

    count = 0
    for word in words:  # using a for loop as required
        if word == search_word:
            count += 1

    return count


# -------------------------------
# Identify most common word
# -------------------------------
def identify_most_common_word(text):
    if text.strip() == "":
        return None

    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, "")

    words = text.split()

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = None
    highest_count = 0

    for word in word_count:
        if word_count[word] > highest_count:
            highest_count = word_count[word]
            most_common = word

    return most_common


# -------------------------------
# Calculate average word length
# -------------------------------
def calculate_average_word_length(text):
    if text.strip() == "":
        return 0

    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, "")

    words = text.split()

    total_length = 0
    word_count = 0

    for word in words:
        total_length += len(word)
        word_count += 1

    if word_count == 0:
        return 0

    return total_length / word_count


# -------------------------------
# Count number of paragraphs
# -------------------------------
def count_paragraphs(text):
    if text.strip() == "":
        return 1  # based on the edge case requirement

    paragraphs = text.split("\n\n")

    count = 0
    for paragraph in paragraphs:
        if paragraph.strip() != "":
            count += 1

    return count


# -------------------------------
# Count number of sentences
# -------------------------------
def count_sentences(text):
    if text.strip() == "":
        return 1  # edge case requirement

    count = 0

    for char in text:
        if char == "." or char == "!" or char == "?":
            count += 1

    return count

