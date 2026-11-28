# Reverse String:
# Write a function that reverses a string. The input string is given as an array of characters s.
# You must do this by modifying the input array in-place with 0(1) extra memory.StopIteration
#Rule: when the problem says "in-place", you must call a mutating method (s.reverse(), s.append, s[i] = ...) — never rebind the name.
def rev_string(s):
    left,right =0, len(s) -1
    while left<right:
        s[left],s[right] =s[right],s[left] #swap
        left +=1
        right -= 1

# Python Built in
def reverse_string(s):
    s.reverse()

# This fails
def reverse_string(s):
    s = s[::-1]        # ← WRONG: creates a new list, original untouched