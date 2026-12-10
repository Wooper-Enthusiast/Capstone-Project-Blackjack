# CIS-116-Capstone-Project-Blackjack
A README containing the application purpose, team members, approved features, Python version, exact run command, file descriptions, usage instructions, and known limitations.

Team Members: Ryan Jahnke, Lucas Manly and Will Graves

Python Version: 3.14

Files used: user_stats.txt, which stores the user's winnings/losses across multiple games.

Purpose: Many people understand probability and risk-reward based decision making, but don’t have much practicing them with real stakes, which can lead to many consequences, such as financial loss in the instance of Blackjack. In turn, this application simulates that types of probability and advanced decision making, without having the user suffer real life consequences. Its primary use would be for users who want entertainment, and/or want to develop their basic strategy and probability standards. Because of the Dealer’s face down card, odds such as busting vs beating the dealer must be weighed and decided, thus letting the user build these decision-making skills based off of their situation and statistical concepts.

Core features: Dealing cards out of deck dictionary, Player can choose to hit or stand after their cards are dealt, standing reveals dealer's card, evaluates, and decides type of game ending based off of user and dealer cards. Outside of game, player has 3 choices: play, view record, or leave. Record is stored in a file, and can be kept track off across multiple instances of the game. Player enters with $500 every time they visit the casino, and they make bets every game. If the player loses enough money so that they cannot meet the minimum bet of $100, they are kicked out of the program.

Responsibilities:

Ryan: hit_card(), round_results(), hit_dealer()

Lucas: draw_cards(), main(), file storage system

Will: Win/loss record for player and dealer file storage system
