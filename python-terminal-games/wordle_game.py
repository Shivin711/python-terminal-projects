import random

print()
print("Welcome to Wordle! You have 6 tries to guess a 5 letter word!")
words = ['maple' , 'house' , 'tiger' , 'lemon' , 'chair' , 'clock' , 'horse' , 'beach' , 'cloud' , 'apple' , 'music' , 'earth' , 'grape' , 'fairy' , 'snake' , 'knife' , 'happy' , 'light' , 'eagle' , 'queen' , 'ocean' , 'ghost' , 'peach' , 'smile' , 'angel' , 'paper' , 'pearl' , 'arrow' , 'storm' , 'jelly' , 'dance' , 'olive' , 'mango' , 'water' , 'magic' , 'truck' , 'candy' , 'plant' , 'bread' , 'grass' , 'brush' , 'boxer' , 'tiger' , 'pilot' , 'chair' , 'spoon' , 'daddy' , 'shiny' , 'juicy' , 'lunch']

word = random.choice(words)

def check():
    print()
    guess = input("Guess a 5 letter word: ")
    print(guess)
    if guess == word:
        print()
        print("Correct Word!")
        exit()
    elif len(guess) != 5:
        print("Guess must be a 5 letter word. Try again.")
    else:
        if guess[0] in word and guess[0] != word[0]:
            print("?" , end="")
        elif guess[0] in word and guess[0] == word[0]:
            print("!" , end="")
        else:
            print(" " , end="")

        if guess[1] in word and guess[1] != word[1]:
            print("?" , end="")
        elif guess[1] in word and guess[1] == word[1]:
            print("!" , end="")
        else:
            print(" " , end="")

        if guess[2] in word and guess[2] != word[2]:
            print("?" , end="")    
        elif guess[2] in word and guess[2] == word[2]:
            print("!" , end="")
        else:
            print(" " , end="")

        if guess[3] in word and guess[3] != word[3]:
            print("?" , end="")
        elif guess[3] in word and guess[3] == word[3]:
            print("!" , end="")
        else:
            print(" " , end="")

        if guess[4] in word and guess[4] != word[4]:
            print("?" , end="")
        elif guess[4] in word and guess[4] == word[4]:
            print("!" , end="")
        else:
            print(" " , end="")        

for i in range(6):
    check()

print()
print("You couldn't guess the word in 6 tries! The word was" , word + ".")