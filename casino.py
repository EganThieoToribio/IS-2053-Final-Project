
import sys
import random

from game_utils import Player
from constants import (
    SLOTS_PRICE,
    CHANCE_CHALLENGE_PRICE,
    RED,
    GREEN,
    YELLOW,
    MAGENTA,
    BOLD,
    RESET,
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
        print(f"{RED}You don't have enough gold to play!{RESET}")
        return

    symbols = ["🍒", "🍋", "⭐", "🔔"]

    results = [
        random.choice(symbols),
        random.choice(symbols),
        random.choice(symbols),
    ]

    print(f"\n{MAGENTA}The slots are spinning...{RESET}")
    print(f"{BOLD}" + " | ".join(results) + f"{RESET}")

    for round_number in range(1, 4):
        input(f"\nPress Enter for round {round_number}...")

        roll = random.randint(1, 6)
        print(f"You rolled a {YELLOW}{BOLD}{roll}{RESET}!")

        if roll == 6:
            print(
                f"{GREEN}{BOLD}"
                "You won! You unlocked the special item!"
                f"{RESET}"
            )
            player.has_glock_with_a_switch = True
            return

        elif (
            results[0] == results[1]
            or results[1] == results[2]
            or results[0] == results[2]
        ):
            winnings = 8
            player.money += winnings

            print(
                f"{GREEN}Nice! You won "
                f"{YELLOW}{winnings} gold{GREEN}!{RESET}"
            )

        else:
            print(f"{RED}No match! Better luck next time.{RESET}")

    print(f"Remaining gold: {YELLOW}{player.money}{RESET}")


def play_chance_challenge(player: Player):
    """Give the player three rounds to win a prize."""

    cost = CHANCE_CHALLENGE_PRICE

    if not player.pay_gold(cost):
        print(f"{RED}You don't have enough gold to play!{RESET}")
        return

    print(f"\n{MAGENTA}{BOLD}Welcome to the Chance Challenge!{RESET}")
    print("You have three rounds.")

    for round_number in range(1, 4):

        input(f"\nPress Enter for round {round_number}...")

        roll = random.randint(1, 6)

        print(f"You rolled a {YELLOW}{BOLD}{roll}{RESET}!")

        if roll == 6:
            print(
                f"{GREEN}{BOLD}"
                "You won! You unlocked the special item!"
                f"{RESET}"
            )

            player.has_glock_with_a_switch = True
            return

        elif roll == 3 or roll == 4:
            print(f"{YELLOW}Nothing happens!{RESET}")

        else:
            print(f"{RED}You lost a life!{RESET}")

            player.update_lives(-1)

            print(f"Remaining lives: {YELLOW}{player.lives}{RESET}")

            # Check whether the player has any lives remaining.
            if player.lives <= 0:

                player.lives = 0

                print(
                    f"\n{RED}{BOLD}"
                    "You have no lives remaining!"
                    f"\nGAME OVER!"
                    f"{RESET}"
                )

                # Terminate the entire game.
                sys.exit()

    print(f"{GREEN}You completed all three rounds!{RESET}")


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
            play_chance_challenge(player)

        elif player_gambling_choice == "3":
            print("You leave the casino.")
            still_gambling = False

        if still_gambling:
            input("Press Enter to continue...")

