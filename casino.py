from game_utils import Player
from text import (
    CASINO_MESSAGE,
    VALID_CASINO_CHOICES,
    CASINO_REPEAT_MESSAGE,
)


def gamble(player: Player):

    still_gambling = True

    while still_gambling:

        player_gambling_choice = input(CASINO_MESSAGE)

        while player_gambling_choice not in VALID_CASINO_CHOICES :
            player_gambling_choice = input(CASINO_REPEAT_MESSAGE)

            if player_gambling_choice == "1":
                