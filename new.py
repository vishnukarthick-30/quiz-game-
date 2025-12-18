# Quiz Game in Python
print("Welcome to the  Quiz Game! ")
print("--------------------------------------")

score = 0

# Ask user if they want to play

# Q1
answer = input("1. Which state in india has the highest literacy rate? ").lower()
if answer == "kerala":
    print("✅ Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 'kerala'.")

# Q2
answer = input("2. What is the purpose of def keyword in python ? ").lower()
if answer == "To define a function":
    print("✅ Correct!")
    score += 1
else:
    print("Wrong! The correct answer 'To define a function'.")

# Q3
answer = input("3. Who developed Python? ").lower()
if "guido" in answer and "rossum" in answer:
    print("✅ Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 'guido van rossum'.")

# Q4
answer = input("4. What is the output of 3 * 2 ** 2? ").strip()
if answer == "12":
    print("✅ Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 12.")

# Q5
answer = input("5.What is the data type of variable x in the code x = [1,2,3,] ?").lower()
if answer == "list":
    print("✅ Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 'list'.")

# Final Score
print("\n--------------------------------------")
print(f" You got {score} out of 5 questions correct!")
percentage = (score / 5) * 100
print(f"Your percentage: {percentage}%")

# Feedback
if score == 5:
    print("🏆 Excellent! You're a genius!")
elif score >= 3:
    print(" Good job! Keep it up!")
else:
    print("Better luck next time!")

print("--------------------------------------")
print("Thanks for playing the Quiz Game! ")