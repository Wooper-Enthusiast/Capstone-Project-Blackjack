import random

def draw_card(deck, cards, state):# drawing function
    random_num = random.randint(0, 12) #create a random object
    if state == "initial": #if this is the inital draw, draw 2 cards for the player
        for i in range(2):
            card = list(deck.keys())[random_num] #get a random card from the deck
            while deck[card] == 0:
                random_num = random.randint(0, 12) #create a new random number
                card = list(deck.keys())[random_num] 
            cards[f"Player Card {i+1}"] = card # adds player card to the cards dictionary
            deck[card] -= 1 #decrease the count of card

            random_num = random.randint(0, 12) # new random
            dealer_card = list(deck.keys())[random_num] #get a random card for the dealer
            while deck[dealer_card] == 0:
                random_num = random.randint(0, 12) #new random
                dealer_card = list(deck.keys())[random_num]
            cards[f"Dealer Card"] = dealer_card # adds dealer card to the cards dictionary
            deck[dealer_card] -= 1 #decrease the count of card

        print(f"Player's cards: {cards['Player Card 1']}, {cards['Player Card 2']}")
        print(f"Dealer's card: {cards['Dealer Card']}")

    elif state == "hit": #if the player chooses to hit
        random_num = random.randint(0, 12)
        card = list(deck.keys())[random_num] #get a random card from the deck
        while deck[card] == 0:
            random_num = random.randint(0, 12)
            card = list(deck.keys())[random_num]
        cards[f"Player Card {len(cards)//2 + 1}"] = card # adds extra player card to the cards dictionary
        deck[card] -= 1 #decrease count

        print(f"Updated Player's cards: {', '.join(cards.values())}")
        print(f"Dealer's card: {cards['Dealer Card']}")

    else:
        print("Invalid state.")



def hit_card(deck, player_hand, player_cards, card_values, ace_eleven): # The function for drawing a new card, while some functions check score, total score eveluation is not included here
    ace_swap = False
    i = 0
    draw = random.randint(0, (len(deck) - 1)) #picks a random index to pick a stored card
    card = list(deck.keys())[draw] 
    while deck[card] <= 0:
        draw = random.randint(0, (len(deck) - 1)) #picks a random index to pick a stored card
        card = list(deck.keys())[draw]
    deck[card] -= 1
    if card == "Ace": #adjusts 11 valued ace count
        ace_eleven += 1
    player_hand.append(card_values[card])
    player_cards[f"{len(player_cards) + 1}"] = card
    score = sum(player_hand)

    if score > 21 and ace_eleven > 0: #makes an 11 valued ace 1 if the score is over 21
        while ace_swap != True: #checks list until it finds an ace to convert
            if player_hand[i] == 11:
                player_hand[i] = 1
                ace_eleven -= 1
                ace_swap = True
            else:
                i += 1
        print(f"You draw an {card}, increasing your score to {score}; however, your Ace has been lowered and your score is now{score - 10}")
    else: #if the 11 doesn't matter (for now)
        print(f"you draw a {card}, increasing your score to {score}.")
    return ace_eleven


def round_results(player_hand): #summarizes the game, add dealer later
    if sum(player_hand) > 21:
        print(f"With a score of {sum(player_hand)}, you lose... Better luck next time!")
    else:
        print(f"With a score of {sum(player_hand)}, you win! Come play again soon!")













def main():
    deck = {'2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4, '8': 4, '9': 4, '10': 4, 'Jack': 4, 'Queen': 4, 'King': 4, 'Ace': 4} #non numbers are the full name for message printing purposes
    card_values ={'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11} #to convert card drwn to their respective score
    player_hand = [] #list containing the values of the players hand
    player_cards = {} #dictionary containing the card names of the players hand
    ace_eleven = 0 #tracks how many aces can be coverted to 1
    print("Welcome to Blackjack!")
    user_input = "playing"
    
    while user_input != "exit": #user playing game
        user_input = input("Do you want to start a new game? (yes/no): ").lower()
        if user_input == "yes": # Start a new game
            print("Starting a new game...")
            deck = {'2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4, '8': 4, '9': 4, '10': 4, 'Jack': 4, 'Queen': 4, 'King': 4, 'Ace': 4} #resets deck
            player_hand = [] #resets player card values
            player_cards = {} #resets the set of player card names
            ace_eleven = 0 #resets convertable aces
            

        elif user_input == "no":
            print("Thank you for playing! Goodbye.")
            user_input = "exit"  # Exit the loop
        else:
            print("Invalid input, please try again.")

main()
