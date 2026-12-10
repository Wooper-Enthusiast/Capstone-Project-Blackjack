import random

def draw_card(deck, card_values, cards_in_play, cards_play_values, ace_eleven):# drawing function
    ace_swap = False
    i = 0
    random_num = random.randint(0, 12) #create a random object
    for i in range(2):
        card = list(deck.keys())[random_num] #get a random card from the deck
        while deck[card] <= 0:
            random_num = random.randint(0, 12) #create a new random number
            card = list(deck.keys())[random_num] 
        cards_in_play["Player"][f"{len(cards_in_play["Player"]) + 1}"] = card # adds player card to the cards dictionary
        if card == "Ace":
            ace_eleven["Player"] += 1
        cards_play_values["Player"].append(card_values[card]) #adds the card value to the list of values for score calculations
        deck[card] -= 1 #decrease the count of card

        random_num = random.randint(0, 12) # new random
        dealer_card = list(deck.keys())[random_num] #get a random card for the dealer
        while deck[dealer_card] <= 0: #rerolls if card has none in storage
            random_num = random.randint(0, 12) #new random
            dealer_card = list(deck.keys())[random_num]
        cards_in_play["Dealer"][f"{len(cards_in_play["Dealer"]) + 1}"] = dealer_card # adds dealer card to the cards dictionary
        if card == "Ace":
            ace_eleven["Dealer"] += 1
        cards_play_values["Dealer"].append(card_values[card]) #adds the card value to the list of values for score calculations
        deck[dealer_card] -= 1 #decrease the count of card

    score = sum(cards_play_values["Player"])
    score_deal = sum(cards_play_values["Dealer"])
    if score > 21 and ace_eleven["Player"] > 0: #makes an 11 valued ace 1 if the score is over 21
            while ace_swap != True: #checks list until it finds an ace to convert
                if cards_play_values["Player"][i] == 11:
                    cards_play_values["Player"][i] = 1
                    ace_eleven["Player"] -= 1
                    ace_swap = True
                else:
                    i += 1

    if score_deal > 21 and ace_eleven["Dealer"] > 0: #makes an 11 valued ace 1 if the score is over 21
            while ace_swap != True: #checks list until it finds an ace to convert
                if cards_play_values["Dealer"][i] == 11:
                    cards_play_values["Dealer"][i] = 1
                    ace_eleven["Dealer"] -= 1
                    ace_swap = True
                else:
                    i += 1

    print(f"Player's cards: {cards_in_play["Player"]['1']}, {cards_in_play["Player"]['2']}")
    print(f"Dealer's cards: one unknown card and {cards_in_play["Dealer"]['2']}")





def hit_card(deck, card_values, cards_in_play, cards_play_values, ace_eleven): # The function for drawing a new card, while some functions check score, total score eveluation is not included here
    ace_swap = False
    i = 0
    draw = random.randint(0, (len(deck) - 1)) #picks a random index to pick a stored card
    card = list(deck.keys())[draw] 
    while deck[card] <= 0:
        draw = random.randint(0, (len(deck) - 1)) #picks a random index to pick a stored card
        card = list(deck.keys())[draw]
    deck[card] -= 1
    if card == "Ace": #adjusts 11 valued ace count
        ace_eleven["Player"] += 1
    cards_play_values["Player"].append(card_values[card])
    cards_in_play["Player"][f"{len(cards_in_play["Player"]) + 1}"] = card
    score = sum(cards_play_values["Player"])

    if score > 21 and ace_eleven["Player"] > 0: #makes an 11 valued ace 1 if the score is over 21
        while ace_swap != True: #checks list until it finds an ace to convert
            if cards_play_values["Player"][i] == 11:
                cards_play_values["Player"][i] = 1
                ace_eleven["Player"] -= 1
                ace_swap = True
            else:
                i += 1
        print(f"You draw an {card}, increasing your score to {score}; however, your Ace has been lowered and your score is now{score - 10}")
    else: #if the 11 doesn't matter (for now)
        if card == "Ace":
            print(f"you draw an {card}, increasing your score to {score}.")
        else:
            print(f"you draw a {card}, increasing your score to {score}.")



def round_results(cards_play_values): #summarizes the game, add dealer later
    if sum(cards_play_values["Player"]) > 21:
        print(f"With a score of {sum(cards_play_values["Player"])}, you lose... Better luck next time!")
        return "loss"
    else:
        print(f"With a score of {sum(cards_play_values["Player"])}, you win! Come play again soon!")
        return "win"



def deal_money(game_ending, bet):
    if game_ending == "natural blackjack":
        bet = round(bet * 2.5)

    elif game_ending == "win":
        bet *= 2

    elif game_ending == "loss":
        bet *= 0

    else:
        bet *= 1

    return bet



def main():
    deck = {'2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4, '8': 4, '9': 4, '10': 4, 'Jack': 4, 'Queen': 4, 'King': 4, 'Ace': 4} #non numbers are the full name for message printing purposes
    card_values ={'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11} #to convert card drwn to their respective score
    cards_in_play = {"Player": {}, "Dealer": {}} #dictionary contains dictionarys of the player's cards and the dealers
    cards_play_values = {"Player": [], "Dealer": []} #same as cards_in_play but for the card values in lists
    ace_eleven ={"Player": 0, "Dealer": 0} #tracks how many aces can be coverted to 1
    user_money = 500 #Starting money for user

    try:
        with open("user_stats.txt", "r") as file:
            print(file.readlines())

    except FileNotFoundError:
        with open("user_stats.txt", "w+") as file:
            file.write(f"Total winnings: 0")
            file.seek(0)
            print(file.readlines())
        
    
    print("Welcome to Blackjack!")
    user_state = "playing"
    
    while user_state != "exit": #user playing game
        print(f"You have ${user_money}")
        user_input = input("Do you want to start a new game? (yes/no): ").lower()
        if user_input == "yes": # Start a new game
            print("Starting a new game...")
            deck = {'2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4, '8': 4, '9': 4, '10': 4, 'Jack': 4, 'Queen': 4, 'King': 4, 'Ace': 4} #resets deck
            cards_play_values["Player"] = [] #resets player card values
            cards_in_play["Player"] = {} #resets the set of player card names
            cards_play_values["Dealer"] = [] #resets dealer card values
            cards_in_play["Dealer"] = {} #resets the set of dealer card names
            ace_eleven = {"Player": 0, "Dealer": 0} #resets convertable aces
            state = "hello :D" #state to keep allowing hits until bust or stand

            if user_money >= 100:
                bet = int(input("How much money do you want to bet (Minimum bet is $100): "))
                while bet < 100 or bet > user_money:
                    if bet < 100:
                        bet = int(input("Your bet does not meet the minimum of $100, please enter more: "))
                    else:
                        bet = int(input(f"You have bet more than you have, you can bet a max of {user_money}: "))

                user_money -= bet # subtracts money user is putting up

                draw_card(deck, card_values, cards_in_play, cards_play_values, ace_eleven)
                print(f"The dealer's score is a flipped card plus {(cards_play_values["Dealer"][1])}.")
                
                while state != "stand":
                    print(f"Your score is {sum(cards_play_values["Player"])}.")
                    if sum(cards_play_values["Player"]) > 21:
                        state = "stand"
                    else:
                        state = input("would you like to Hit or Stand? ").lower()
                        if state == "hit":
                            hit_card(deck, card_values, cards_in_play, cards_play_values, ace_eleven)
                        elif state == "stand":
                            state = "stand"
                        else:
                            print("Invalid input, try again")
                            state = "hit"

                #insert dealer stuff here
                game_ending = round_results(cards_play_values)

                bet = deal_money(game_ending, bet)
                user_money += bet

                with open("user_stats.txt", "w+") as file:
                    file.seek(0)
                    file.write(f"Your total winnings: {user_money - 500}")
                    file.seek(0)
                    print(file.readlines())

            else:
                print("You do not have enough money to meet minimum bet, you will now be kicked out")
                user_state = "exit"

        elif user_input == "no":
            print("Thank you for playing! Goodbye.")
            user_state = "exit"  # Exit the loop
        else:
            print("Invalid input, please try again.")

main()