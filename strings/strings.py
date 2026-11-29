def format_name(full_name):
    new_name = full_name.lower().title().strip()
    # print(new_name)




format_name('  tHOMAS jOHN smith')


def word_stats(sentence):
    # 1. Clean up: lowercase and strip punctuation
    cleaned = sentence.lower()
    for p in ".,!?:;":
        cleaned = cleaned.replace(p, "")

    words = cleaned.split()

    # 2. Characters (no spaces): uses the original, so punctuation counts
    char_count = len(sentence.replace(" ", ""))

    # 3. Longest word: keep track of the best so far
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word

    # 4. Vowels
    vowels = 0
    for char in cleaned:
        if char in "aeiou":
            vowels += 1

    # 5. Palindrome: remove spaces too, then compare to its reverse
    letters_only = cleaned.replace(" ", "")
    is_palindrome = letters_only == letters_only[::-1]

    # 6. Most common word: best so far again
    most_common = ""
    most_count = 0
    for word in words:
        count = words.count(word)
        if count > most_count:
            most_common = word
            most_count = count

    print(f"Characters (no spaces): {char_count}")
    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print(f"Vowels: {vowels}")
    print(f"Is palindrome: {is_palindrome}")
    print(f"Most common word: {most_common} ({most_count} times)")


word_stats("The quick brown fox jumps over the lazy dog. The end!")
word_stats("A man, a plan, a canal: Panama")