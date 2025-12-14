import random
import time

deck = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'K', 'Q', 'A']
player_hand = []
dealer_hand = []

def card_value(card):
    if card == 'A':
        return 11
    elif card == 'K' or card == 'Q' or card == 'J':
        return 10
    else:
        return int(card)

def hand_total(hand):
    total = 0
    for card in hand:
        total += card_value(card)
    return total

def deal_cards():
    player_hand.append(random.choice(deck))
    player_hand.append(random.choice(deck))
    dealer_hand.append(random.choice(deck))
    dealer_hand.append(random.choice(deck))

def deal_hit(turn):
    if turn == 1:
        player_hand.append(random.choice(deck))
    else:
        dealer_hand.append(random.choice(deck))

def display_hand(hand):
    display = ""
    for card in hand:
        if len(display) > 0:
            display += ","
        display += card
    return display

print("------------------------WELCOME TO BLACKJACK!-------------------------")
print("A game of fun...")
print("Note: There is a different rule than usual. An ace is always 11. Good luck!")
print("")

play_again = "Yes"

while play_again == "Yes" or play_again == "yes":

    deal_cards()
    turn = 1
    player_bust = False
    display = display_hand(player_hand)
    print("Your hand: %s" % display)

    while turn == 1:
        print("Do you want a hit?")
        hit = input ("Yes or No: ")
        if hit == "Yes" or hit == "yes":
            deal_hit(turn)
            display = display_hand(player_hand)
            print("Your hand: %s" % display)
            player_points = hand_total(player_hand)
            if (player_points > 21):
                print("You Bust")
                player_bust = True
                turn = 2
        else:
            turn = 2

    dealer_bust = False
    dealer_points = hand_total(dealer_hand)
    display = display_hand(dealer_hand)
    print("Dealer's hand: %s" % display)
    time.sleep(2)
    
    if player_bust:
        print("")
    else:
        if dealer_points < 16:
            deal_hit(turn)
            print("Dealer hit...")
            display = display_hand(dealer_hand)
            time.sleep(2)
            print("Dealer's hand: %s" % display)
            dealer_points = hand_total(dealer_hand)
            time.sleep(2)
            if dealer_points > 21:
                print("Dealer busts!")
                dealer_bust = True
                                            
    player_points = hand_total(player_hand)
    dealer_points = hand_total(dealer_hand)
    if (player_bust == False and player_points > dealer_points or dealer_bust):
        print("You Win with %i!!!" % player_points)
    elif (dealer_bust == False and player_points < dealer_points) or (player_bust == True) or (player_points == dealer_points):
        print("Dealer Wins with %i!!!" % dealer_points)
    
    print("")
    print("Do you want to play again?")
    player_hand.clear()
    dealer_hand.clear()
    play_again = input("Yes or No: ")
    print("")