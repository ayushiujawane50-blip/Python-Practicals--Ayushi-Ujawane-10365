# Unit 1 - Q1.2

text = input("Enter a paragraph: ")
password = input("Enter password: ")

words = text.split()
sentences = text.count(".") + text.count("!") + text.count("?")

upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

print("Palindrome words:")
for w in words:
    if len(w) > 1 and w.lower() == w[::-1].lower():
        print(w)

print("Reversed words:")
for w in words:
    print(w[::-1], end=" ")

print("\nMasked preview:", text[:3] + "*" * max(0, len(text)-3))

score = 0
if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("\nPassword strength:", score, "/5")
