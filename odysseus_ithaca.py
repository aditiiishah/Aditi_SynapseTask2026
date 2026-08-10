word = "ITHACA"

required = {}

for ch in word:
    required[ch] = required.get(ch, 0) + 1

letters = input("Enter the letters: ").replace(" ", "")

count = {}

for i, ch in enumerate(letters, 1):
    ch = ch.upper()
    count[ch] = count.get(ch, 0) + 1

    possible = True

    for letter in required:
        if count.get(letter, 0) < required[letter]:
            possible = False
            break

    if possible:
        print(i)
        break
else:
    print(-1)