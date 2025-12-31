def reverse_vowel(word):
    word = list(word)
    vowels = set('aeiouAEIOU')
    
    j, k = 0, len(word) - 1
    
    while j < k:
        if word[j] not in vowels:
            j += 1
        elif word[k] not in vowels:
            k -= 1
        else:
            word[j], word[k] = word[k], word[j]
            j += 1
            k -= 1
            
    return ''.join(word)

print(reverse_vowel("jaydeep"))   # jeadyep
print(reverse_vowel("leetcode")) # leotcede
print(reverse_vowel("hello"))    # holle
print(reverse_vowel("AEIOU"))    # UOIEA
