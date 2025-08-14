# Author: Caitlyn Hawkins
# GitHub username: CHawkins123
# Date: 8/13/25
# Description: Function counts how many times
#              each letter appears in a string
#              and returns the result in a dictionary


def count_letters(s):
    """
    Counts the number of each letter in a string.
    Only letters are counted (A-Z)
    :param s: The input string. May contain letters, numbers, spaces, and punctuation.
    :return:
        dict: A dictionary where each key is an uppercase letter found in the string
              and each value is how many times that letter appears.
    """
    counts = {}
    for ch in s:
        if ch.isalpha():
            ch = ch.upper()
            if ch in counts:
                counts[ch] += 1
            else:
                counts[ch] = 1
    return counts
