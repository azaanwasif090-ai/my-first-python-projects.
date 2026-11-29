print("Welcome to my History Quiz!")
score = 0

# Question 1
answer1 = input("1. Which ancient civilization built the pyramids of Giza? ")
if answer1.lower() == "egypt" or answer1.lower() == "ancient egypt":
    print("Correct!")
    score = score + 1
else:
    print("Not quite! The answer is Ancient Egypt.")

# Question 2
answer2 = input("2. In what year did Pakistan gain independence? ")
if answer2 == "1947":
    print("Correct!")
    score = score + 1
else:
    print("Close! It was 1947.")

print("You scored", score, "out of 2!")
