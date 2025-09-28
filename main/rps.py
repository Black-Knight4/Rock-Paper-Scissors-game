import random
choices = ["Rock", "Paper", "Scissors"]
running = True
while running:
    player = None
    computer = random.choice(choices)

    while player not in choices:
        player = input("Choose rock, paper, or scissors: ")
        player = player.capitalize()

    print(f"Computer chose: {computer}")
    print(f"You chose: {player}")
    if player=="Paper" and computer=="Rock" or player=="Rock" and computer=="Scissors" or player=="Sccisors" and computer=="Paper":
        print("You won!")
    elif player == computer:
        print("Its a tie!")
    else:
        print("You lost :( ")
    again = input("Do you want to play again?(Y/N): ")
    if again.upper() == "N":
        print("Thanks for playing!")
        running = False




