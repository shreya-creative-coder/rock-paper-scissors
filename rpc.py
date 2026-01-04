# import random
# choices = {
#     0: "\U0001FAA8",  # Rock 🪨
#     1: "\U0001F4C3",  # Paper 📃
#     2: "\u2702"       # Scissors ✂
# }
# def play_game():
#     try:
#         user_choice = int(input(
#  '''\nEnter your choice:


# "0" for "\U0001FAA8" (Rock)
# "1" for "\U0001F4C3" (Paper)
# "2" for "\u2702" (Scissors)
# Your choice: '''
#         ))
#         if user_choice not in [0, 1, 2]:
#             print("Invalid input!")
#             return
#         computer_choice = random.randint(0, 2)
#         print(f"\nYou chose: {choices[user_choice]}")
#         print(f"Computer chose: {choices[computer_choice]}")
#         if computer_choice == user_choice:
#             print("It's a draw!!!")
#         elif (computer_choice == 0 and user_choice == 2) or \
#              (computer_choice == 2 and user_choice == 1) or \
#              (computer_choice == 1 and user_choice == 0):
#             print("You lose!!!")
#         else:
#             print("You win!!!")
#     except ValueError:
#        print("Invalid input! Please enter a number (0, 1, or 2).")
# while True:
#     play_game()
#     again = input("\nWould you like to play again? (yes/no): ").lower()
#     if again not in ["yes", "y"]:
#         print("Thanks for playing! 👋")
#         break
import random
import time

choices = {
    0: "🪨 Rock",
    1: "📃 Paper",
    2: "✂ Scissors"
}

print("🎮 Rock Paper Scissors Game Started!")
print("-----------------------------------")

while True:
    print("\nEnter your choice:")
    print("0 → Rock")
    print("1 → Paper")
    print("2 → Scissors")

    user_input = input("Your choice (0/1/2): ").strip()

    # Force check for empty input
    if user_input == "":
        print("⚠ Please type something!")
        continue

    # Validate number
    if not user_input.isdigit():
        print("❌ Invalid input! Enter 0, 1, or 2.")
        continue

    user_choice = int(user_input)

    if user_choice not in [0, 1, 2]:
        print("❌ Invalid choice! Choose 0, 1, or 2.")
        continue

    computer_choice = random.randint(0, 2)

    print("\nYou chose:", choices[user_choice])
    time.sleep(0.5)
    print("Computer chose:", choices[computer_choice])

    if user_choice == computer_choice:
        print("🤝 It's a DRAW!")
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        print("🎉 YOU WIN!")
    else:
        print("💀 YOU LOSE!")

    again = input("\nPlay again? (y/n): ").lower().strip()
    if again not in ["y", "yes"]:
        print("\nThanks for playing! 👋")
        break
