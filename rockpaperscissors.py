import random

def get_computers_choice():
    random_number = random.randint(1, 3)
    options = {1: "rock", 2: "paper", 3: "scissors"}
    return options[random_number]

def get_user_input():
    while True:
        user_input = input("Enter rock/paper/scissors: ").lower()
        if user_input in ["rock", "paper", "scissors"]:
            return user_input

def get_result(user_pick, computer_pick):
    if computer_pick == user_pick:
        return "It's a Tie"
    elif user_pick == "paper" and computer_pick == "rock":
        return "You win!"
    elif user_pick == "rock" and computer_pick == "scissors":
        return "You win!"
    elif user_pick == "scissors" and computer_pick == "paper":
        return "You win!"
    else:
        return "Computer wins!"

def main():
    user_score = 0  # Initialize user score
    computer_score = 0  # Initialize computer score
    
    print("Welcome to Rock, Paper, Scissors!")
    
    # Loop for multiple rounds
    while True:
        # Step 1: Take the user's choice
        user_input = input("\nEnter your choice (rock, paper, scissors) or 'exit' to quit: ").lower()
        
        # Allow the user to quit the game
        if user_input == "exit":
            print("Thanks for playing!")
            break
        
        # Validate user input
        if user_input not in ["rock", "paper", "scissors"]:
            print("Invalid input! Please choose rock, paper, or scissors.")
            continue
        
        # Step 2: Get the computer's choice
        computer_input = get_computers_choice()
        print(f"Computer chooses: {computer_input}")
        
        # Step 3: Determine the winner
        result = get_result(user_input, computer_input)
        print(result)
        
        # Update the scores based on the result
        if result == "You win!":
            user_score = user_score+1
        elif result == "Computer wins!":
            computer_score = computer_score+1
        
        # Display the current scores
        print(f"Score - You: {user_score} | Computer: {computer_score}")

# Run the game
if __name__ == "__main__":
    main()