# Quiz Game
# A simple quiz game with 5 questions. Each correct answer gives 1 mark.
# At the end, displays the score out of 5.

print("Welcome to the Quiz Game!")
score = 0

# Question 1
print("Question 1: What comes after 11 in counting?")
answer = int(input("Your answer: "))
if answer == 12:
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The correct answer is 12.")

# Question 2
print("Question 2: How many hours in a day?")
answer = int(input("Your answer: "))
if answer == 24:
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The correct answer is 24.")

# Question 3
print("Question 3: Why do you go to school?")
answer = input("Your answer: ").lower()  # Make case-insensitive
if answer == "study":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The correct answer is study.")

# Question 4
print("Question 4: Colour which symbolizes danger?")
answer = input("Your answer: ").lower()
if answer == "red":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The correct answer is red.")

# Question 5
print("Question 5: What is the color of blood?")
answer = input("Your answer: ").lower()
if answer == "red":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! The correct answer is red.")

# Final score
print(f"Your final score is {score} out of 5.")

# Optional: Add grading
if score == 5:
    print("Grade: A+ - Excellent!")
elif score >= 4:
    print("Grade: A - Very Good!")
elif score >= 3:
    print("Grade: B - Good!")
elif score >= 2:
    print("Grade: C - Satisfactory!")
else:
    print("Grade: D - Needs Improvement!")