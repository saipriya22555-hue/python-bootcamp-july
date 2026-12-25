word=input("Enter a sentence:")
print("Reverse word:",word[::-1])
clean_word = word.strip().lower()

print("Palindrome:", clean_word == clean_word[::-1])
vowels=0
consonants=0

for i in clean_word:
    if i in "aeiou":
        vowels=vowels+1
        
    elif i.isalpha():
        consonants = consonants + 1
        
print("vowels:",vowels)
print("consonants:",consonants)
print("total character:",len(clean_word))
print("Total words:",len(clean_word.split()))
