import random
import string

user_score = 0
computer_score = 0
while True:
    emoji = {"s": "✂️", "r": "🪨", "p": "📄"}
    chose = ("s", "r", "p")
    user_choice = input("Enter  Scissors,  Rock,  Paper: ")
    if user_choice not in chose:
        print("Invalid choice! Please choose S, R, or P.")
        continue
    computer_choice = random.choice(chose)
    print(f"user chose  the:  {emoji[user_choice]}")
    print(f"computer chose the: {emoji[computer_choice]}")
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
            (user_choice == "S" and computer_choice == "P") or
            (user_choice == "R" and computer_choice == "S") or
            (user_choice == "P" and computer_choice == "R")):

        print("You win!")
        user_score += 1
    else:
        print("Computer wins!")
        computer_score += 1
    play_again = input("Do you want to play again? (y/n): ")
    if play_again == "n":
        break
    
        

print(f"Final Scores - You: score {user_score}, Computer: score {computer_score}")