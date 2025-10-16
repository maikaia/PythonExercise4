# Exercise 3

array = []

print("This program is gonna ask for 5 strings")

for x in range(5) :
    str = input(f"Please enter string number {x+1}: ")
    array.append(str)

array.sort()

for x in range(5) :
    print(array[x])