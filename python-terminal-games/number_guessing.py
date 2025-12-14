import random

print("Welcome to Number Guessing Game!")
target = random.randint(1 , 100)
won = 0
lost = 0

def set_guesses():
    global guesses
    print()
    try:
        guess_num = int(input("Choose difficulty mode on a scale of 1-3:  "))
        if guess_num == 1:
            guesses = 10
        elif guess_num == 2:
            guesses = 8
        elif guess_num == 3:
            guesses = 6
    except ValueError:
        print("ERROR: Invalid input. Please try again.")
        set_guesses()

def create_bomb():
    global bomb
    bomb = random.randint(1 , 100)
    if abs(bomb - target) > 15 or bomb == target:
        create_bomb()

def win_loss_replay():
    global target
    print()
    print("GAMES WON:" , won)
    print("GAMES LOST:" , lost)
    print()
    replay = input("Do you want to play again? (anything other than a 'yes' is autocorrected to 'no.')").lower()
    if replay == "yes":
        target = random.randint(1 , 100)
        game()
    else:
        print("Bye!")
        exit()

def game():
    global won
    global lost
    global guesses
    set_guesses()
    create_bomb()
    print("Guesses left:" , guesses)
    while guesses > 0:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
        except ValueError:
            print("ERROR: Not a number. Please try again.")
            continue

        if guess < 1 or guess > 100:
            print("ERROR: Out of range. Please try again.")
            continue
        
        guesses = guesses - 1
        print()

        if abs(target - guess) > 75:
            print("Guess is VERY FAR (75-100 away) from the target number!")
        elif abs(target - guess) > 50 and abs(target - guess) < 76:
            print("Guess is FAR (51-75 away) from the target number!")
        elif abs(target - guess) > 30 and abs(target - guess) < 51:
            print("Guess is NOT TOO CLOSE OR FAR (31-50 away) from the target number!")
        elif abs(target - guess) > 20 and abs(target - guess) < 31:
            print("Guess is CLOSE (21-30 away) from the target number!")
        elif abs(target - guess) > 10 and abs(target - guess) < 21:
            print("Guess is ALMOST THERE (11-20 away) from the target number!")
        elif abs(target - guess) > 5 and abs(target - guess) < 11:
            print("Guess is EXTREMELY CLOSE (6-10 away) from the target number!")
        elif abs(target - guess) > 0 and abs(target - guess) < 6:
            print("Guess is ON THE SPOT (1-5 away) from the target number!")
        else:
            print("YOU GUESSED IT CORRECTLY! The bomb number was" , str(bomb) + ".")
            won = won + 1
            win_loss_replay()

        if abs(bomb - guess) > 75:
            print("Guess is VERY FAR (75-100 away) from the bomb number!")
        elif abs(bomb - guess) > 50 and abs(bomb - guess) < 76:
            print("Guess is FAR (51-75 away) from the bomb number!")
        elif abs(bomb - guess) > 30 and abs(bomb - guess) < 51:
            print("Guess is NOT TOO CLOSE OR FAR (31-50 away) from the bomb number!")
        elif abs(bomb - guess) > 20 and abs(bomb - guess) < 31:
            print("Guess is CLOSE (21-30 away) from the bomb number!")
        elif abs(bomb - guess) > 10 and abs(bomb - guess) < 21:
            print("Guess is ALMOST THERE (11-20 away) from the bomb number!")
        elif abs(bomb - guess) > 5 and abs(bomb - guess) < 11:
            print("Guess is EXTREMELY CLOSE (6-10 away) from the bomb number!")
        elif abs(bomb - guess) > 0 and abs(bomb - guess) < 6:
            print("Guess is ON THE SPOT (1-5 away) from the bomb number!")
        else:
            print("YOU HIT THE BOMB!")
            break

        print("Guesses left:" , guesses)
        print()
    
    print("GAME OVER! The target number was" , target , "and the bomb number was" , str(bomb) + ".")
    lost = lost + 1
    win_loss_replay()

game()