import random
from art import logo


def score_calculation(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return "Blackjack"
    if sum(cards) > 21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
    return sum(cards)


def choose_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw "
    elif computer_score == "Blackjack":
        return "Lose, opponent has Blackjack "
    elif user_score == "Blackjack":
        return "Win with a Blackjack "
    elif user_score > 21:
        return "You went over. You lose "
    elif computer_score > 21:
        return "Opponent went over. You win "
    elif user_score > computer_score:
        return "You win "
    else:
        return "You lose "


def play_game():
    print(logo)
    user_cards = []
    computer_cards = []
    is_game_over = False
    for item in range(2):
        user_cards.append(choose_card())
        computer_cards.append(choose_card())

    while not is_game_over:
        user_score = score_calculation(user_cards)
        print(f" Your cards : {user_cards} , your score : {user_score}")
        computer_score = score_calculation(computer_cards)
        print(f"Computer cards : {computer_cards[0]} ")

        if user_score == "Blackjack" or computer_score == "Blackjack" or user_score > 21:
            is_game_over = True
        else:
            user_choice = input("Type 'y' to get another card, type 'n' to pass : ")
            if user_choice == 'y':
                user_cards.append(choose_card())
            else:
                is_game_over = True

    while score_calculation(computer_cards) != "Blackjack" and score_calculation(computer_cards) < 17:
        computer_cards.append(choose_card())

    user_score = score_calculation(user_cards)
    computer_score = score_calculation(computer_cards)

    print(f"\nYour final cards: {user_cards}, final score: {user_score}")
    print(f"Computer's final cards: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    print("\n" * 20)
    play_game()