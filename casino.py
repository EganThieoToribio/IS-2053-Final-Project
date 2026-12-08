
import random

from game_utils import Player
from constants import (
    SLOTS_PRICE,
    CHANCE_CHALLENGE_PRICE,
)
from text import (
    CASINO_MESSAGE,
    VALID_CASINO_CHOICES,
    CASINO_REPEAT_MESSAGE,
)


def play_slots(player: Player):
    """Play a simple slots game using in-game gold."""

    cost = SLOTS_PRICE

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


def play_chance_challenge(player: Player):
    """Give the player three rounds to win a prize."""

    cost = CHANCE_CHALLENGE_PRICE

    if not player.pay_gold(cost):
        print("You don't have enough gold to play!")
        return

    print("\nWelcome to the Chance Challenge!")
    print("You have three rounds.")

    for round_number in range(1, 4):

        input(f"\nPress Enter for round {round_number}...")

        roll = random.randint(1, 6)
        print(f"You rolled a {roll}!")

        if roll == 6:
            print("You won! You unlocked the special ability!")
            player.has_glock_with_a_switch = True
            return

        elif roll == 3 or roll == 4:
            print("Nothing happens!")

        else:
            print("You lost a life!")

            # Use the Player's life-management system.
            player.take_damage(player.health)

            if player.health <= 0 and player.lives <= 0:
                print("You have no lives remaining!")
                return

    print("You completed all three rounds!")


def gamble(player: Player):
    """Allow the player to choose a casino game."""

    still_gambling = True

    while still_gambling and player.is_alive():

        player_gambling_choice = input(CASINO_MESSAGE)

        while player_gambling_choice not in VALID_CASINO_CHOICES:
            player_gambling_choice = input(CASINO_REPEAT_MESSAGE)

        if player_gambling_choice == "1":
            play_slots(player)

        elif player_gambling_choice == "2":
            play_chance_challenge(player)

        elif player_gambling_choice == "3":
            print("You leave the casino.")
            still_gambling = False

        if player.health <= 0 and player.lives <= 0:
            print("\nYou have no lives remaining. Game over!")
            return

        if still_gambling:
            input("Press Enter to continue...")
