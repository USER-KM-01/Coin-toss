import random

print("Who are you?")
name = input("> ")
print(f"Hello, {name}!")

print("Tossing a coin...")
heads, tails = 0, 0
for i in range(1, 4):
    result = random.choice(["Heads", "Tails"])
    if result == "Heads":
        heads += 1
    else:
        tails += 1
    print(f"Round {i}: {result}")
print(f"Heads: {heads}, Tails: {tails}")
if heads > tails :
    print("{name} won!")
else:
    print("{name} lost")
