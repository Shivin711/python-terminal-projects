import random

ing = ["flour", "sugar", "salt", "butter", "eggs", "milk", "onions", "water", "cheese", "pepper", "chocolate"]
mea = ["cups", "ounces", "spoons", "teaspoons", "plates"]

print("\n~WELCOME TO THE SILLY RECIPE BUILDER~")
print("-----------------------------------------\n")

def substitute_ingredient():

    global ing1, ing2, ing3

    if ing1 not in ing:
        choice = random.randint(1, 2)
        if choice == 1:
            ing1 = random.choice(ing)
    
    if ing2 not in ing:
        choice = random.randint(1, 2)
        if choice == 1:
            ing2 = random.choice(ing)

    if ing3 not in ing:
            choice = random.randint(1, 2)
            if choice == 1:
                ing3 = random.choice(ing)


def randomly_generate():
    global listi
    ing1 = random.choice(ing)
    ing2 = random.choice(ing)
    ing3 = random.choice(ing)
    qua1 = random.randint(2, 10)
    qua2 = random.randint(2, 10)
    qua3 = random.randint(2, 10)
    mea1 = random.choice(mea)
    mea2 = random.choice(mea)
    mea3 = random.choice(mea)
    listi = [[ing1, qua1, mea1], [ing2, qua2, mea2], [ing3, qua3, mea3]]

    template_to_recipe()

def play_again():
    again = input("Want to make another recipe? (y/n)  ").lower()
    if again == "y":
        print("Okay, generating a new recipe!")
        generate_recipe()
    elif again == "n":
        print("Okay, bye!")
        exit()
    else:
        print("Autocorrecting to 'no.' Okay, bye!")
        exit()

def template_to_recipe():
    temp1 = f"Put the {listi[0][1]} {listi[0][2]} of {listi[0][0]} in a bowl."\
            f" Then, sprinkle {listi[1][1]} {listi[1][2]} of {listi[1][0]}."\
            f" Heat in the microwave for {random.randint(1, 20)} min. and mix"\
            f" {listi[2][1]} {listi[2][2]} of {listi[2][0]}."

    temp2 = f"Put the {listi[1][1]} {listi[1][2]} of {listi[1][0]} in a beaker. "\
            f"Squeeze {listi[2][1]} {listi[2][2]} of {listi[2][0]} over it "\
            f"while mixing this with a spoon. Pour water into the beaker and "\
            f"continue to mix. Wait for {random.randint(1, 20)} min. and "\
            f"add {listi[0][1]} {listi[0][2]} of {listi[0][0]} to the beaker."

    temp3 = f"Pour {listi[0][1]} {listi[0][2]} of {listi[0][0]} into a pan."\
            f" Sprinkle {listi[1][1]} {listi[1][2]} of {listi[1][0]} over it. "\
            f"Heat in the microwave for {random.randint(5, 15)} min., then "\
            f"add {listi[2][1]} {listi[2][2]} of {listi[2][0]} and mix."

    temp4 = f"Put the {listi[2][1]} {listi[2][2]} of {listi[2][0]} in a bowl. "\
            f"Then pour {listi[0][1]} {listi[0][2]} of {listi[0][0]} over it. "\
            f"Wait for {random.randint(1, 10)} minutes. Squeeze {listi[1][1]} {listi[1][2]} of {listi[1][0]} on top."

    temp5 = f"Squeeze {listi[2][1]} {listi[2][2]} of {listi[2][0]} into a "\
            f"plate, then mix in {listi[0][1]} {listi[0][2]} of {listi[0][0]}. "\
            f"Heat in the microwave for {random.randint(3, 8)} min. After "\
            f"waiting for {random.randint(1, 5)} min., sprinkle {listi[1][1]} "\
            f"{listi[1][2]} of {listi[1][0]}."

    templates = [temp1, temp2, temp3, temp4, temp5]
    print("\n" , random.choice(templates) , "\n")
    play_again()

def generate_recipe():
    global ing1, ing2, ing3, qua1, qua2, qua3, mea1, mea2, mea3, listi

    mode = input("Manually or randomly? (m/r)  ").lower()
    if mode == "m":
        ing1 = input("What is ingredient 1?  ")
        qua1 = input("What is the quantity for the ingredient?  ")
        mea1 = input("What are the units used for the ingredient?  ")
        print()

        ing2 = input("What is ingredient 2?  ")
        qua2 = input("What is the quantity for the ingredient?  ")
        mea2 = input("What are the units used for the ingredient?  ")
        print()

        ing3 = input("What is ingredient 3?  ")
        qua3 = input("What is the quantity for the ingredient?  ")
        mea3 = input("What are the units used for the ingredient?  ")
        print()

        serv = input("How many current servings are there for the recipe?  ")
        substitute_ingredient()
        listi = [[ing1, qua1, mea1], [ing2, qua2, mea2], [ing3, qua3, mea3]]
        template_to_recipe()

    elif mode == "r":
        randomly_generate()
    else:
        print("Autocorrecting to randomly.")
        randomly_generate()

generate_recipe()