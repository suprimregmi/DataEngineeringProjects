# Given two Strings S and T return True if t is an anagram of s and false otherwise
def is_anagram(word1: str, word2: str) -> bool:
    if len(word1) != len(word2):
        return False
    return sorted(word1) == sorted(word2)



# 1 liner:
"""
def is_anagram(word1: str, word2: str)--> bool:
	return Counter(word1) == Counter(word2)
"""
