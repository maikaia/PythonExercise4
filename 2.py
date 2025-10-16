# Exercise 2
total = 0

letter = input()

while letter[0] != "?":
    if len(letter) > 1 :
        print("Please try again!")
    if letter.isupper() & letter.isalpha() :
        total += 1
    letter = input()
print(int(total))
