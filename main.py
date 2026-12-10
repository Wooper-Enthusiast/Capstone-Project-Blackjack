def main():
    print("Welcome to Blackjack!")
    user_input = "playing"
    while user_input == "playing": #user playing game
        user_input = input("Do you want to start a new game? (yes/no): ").lower()
        if user_input == "yes":
            # Start a new game
            print("Starting a new game...")
            # Add game logic here
        elif user_input == "no":
            print("Thank you for playing! Goodbye.")
            user_input = "exit"  # Exit the loop
        else:
            print("Invalid input, please try again.")

main()
