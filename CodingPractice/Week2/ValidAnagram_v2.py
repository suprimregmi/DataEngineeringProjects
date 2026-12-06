def is_anagram(word1: str, word2: str) -> bool:
    if len(word1) != len(word2):
        return False

    counter = {}
    for ch in word1:
        counter[ch] = counter.get(ch, 0) + 1

    for ch in word2:
        if ch not in counter:
            return False
        counter[ch] -= 1
        if counter[ch] < 0:
            return False

    return True