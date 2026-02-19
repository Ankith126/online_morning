name = input("Enter your name: ")

vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0

for ch in name:
    if ch.isalpha():        # Check if it's a letter
        if ch in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

print("Vowels:", vowel_count)
print("Consonants:", consonant_count)
