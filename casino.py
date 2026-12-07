
import random

from game_utils import Player
from text import (
    CASINO_MESSAGE,
    VALID_CASINO_CHOICES,
    CASINO_REPEAT_MESSAGE,
)


def play_slots(player: Player):
    """Play a simple slots game using in-game gold."""

    cost = 5

    if not player.pay_gold(cost):
        print("You don't have enough gold to play!")
        return

    symbols = ["🍒", "🍋", "⭐", "🔔"]

    results = [
        random.choice(symbols),
        random.choice(symbols),
        random.choice(symbols),
    ]

    print("\nThe slots are spinning...")
    print(" | ".join(results))

    if results[0] == results[1] == results[2]:
        winnings = 15
        player.money += winnings
        print(f"JACKPOT! You won {winnings} gold!")

    elif (
        results[0] == results[1]
        or results[1] == results[2]
        or results[0] == results[2]
    ):
        winnings = 8
        player.money += winnings
        print(f"Nice! You won {winnings} gold!")

    else:
        print("No match! Better luck next time.")

    print(f"Remaining gold: {player.money}")


def gamble(player: Player):
    """Allow the player to choose a casino game."""

    still_gambling = True

    while still_gambling:
        player_gambling_choice = input(CASINO_MESSAGE)

        while player_gambling_choice not in VALID_CASINO_CHOICES:
            player_gambling_choice = input(CASINO_REPEAT_MESSAGE)

        if player_gambling_choice == "1":
            play_slots(player)

        elif player_gambling_choice == "2":
            print("Blackjack is coming soon!")

        elif player_gambling_choice == "3":
            print("This game is not available yet!")

        elif player_gambling_choice == "4":
            print("You leave the casino.")
            still_gambling = False

        if still_gambling:
            input("Press Enter to continue...")
