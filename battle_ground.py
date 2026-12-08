
# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
import sys
import random

from constants import RPS_MAP, GLOCK_WITH_A_SWITCH_DAMAGE, RED, GREEN, YELLOW, CYAN, BOLD, RESET
from game_utils import Player, Enemy, GLOCK
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """
    Check whether the battle has ended.
    """

    fights_over = False
    winner = ""

    if enemy.health <= 0:
        fights_over = True
        winner = "player"

    elif player.health <= 0:
        fights_over = True
        winner = "enemy"

    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """
    Ask the player whether they want to fight or run.
    """

    fight_message = FIGHT_RUN_MESSAGE

    fight_message = fight_message.replace("~ENEMYNAME~", enemy.name)
    fight_message = fight_message.replace("~HEALTH~", str(player.health))

    fight_run_choice = input(fight_message).strip()

    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE).strip()

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """
    Determine the winner of one Rock-Paper-Scissors round.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
    """
    if player_rps_choice == GLOCK:
        enemy_choice_text = RPS_MAP[enemy_rps_choice]
        print()
        print(f"You picked: {CYAN}{BOLD}Glock with a Switch{RESET}")
        print(f"They picked: {RED}{enemy_choice_text}{RESET}")
        print()
        print(f"{GREEN}{BOLD}BRRRRRR! The Glock with a switch shreds {enemy_choice_text}!{RESET}")
        return 1
    # Convert the numeric choices into words.
    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {CYAN}{player_choice_text}{RESET}")
    print(f"They picked: {RED}{enemy_choice_text}{RESET}")
    print()

    # Check if both players selected the same choice.
    if player_rps_choice == enemy_rps_choice:
        print(f"{YELLOW}You both chose {player_choice_text}{RESET}")
        return 3

    # Check all three ways the player can win.
    elif (
        # Rock beats Scissors
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or
        # Paper beats Rock
        (player_rps_choice == 2 and enemy_rps_choice == 1)
        or
        # Scissors beat Paper
        (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"{GREEN}You win! {player_choice_text} "
            f"beats {enemy_choice_text}!{RESET}"
        )
        return 1

    # If the player did not win or draw,
    # the enemy wins.
    else:
        print(
            f"{RED}You lose! {enemy_choice_text} "
            f"beats {player_choice_text}!{RESET}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy,
    player_rps_choice: int = 0,
):
    """
    Apply damage based on the result of a Rock-Paper-Scissors round.
    """

    # Player wins: enemy takes damage.
    if rps_outcome == 1:

        if player_rps_choice == GLOCK and player.has_glock_with_a_switch:
            dmg_amount = GLOCK_WITH_A_SWITCH_DAMAGE
        else:
            dmg_amount = random.randint(
                player.min_damage,
                player.max_damage
            )

        print(
            f"You deal {GREEN}{BOLD}{dmg_amount}{RESET} "
            f"damage to the enemy!"
        )

        enemy.take_damage(dmg_amount)
    # Enemy wins: player takes damage.
    elif rps_outcome == 2:

        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        print(f"You take {RED}{BOLD}{dmg_amount}{RESET} damage!")

        player.take_damage(dmg_amount)
    # Draw: no damage.
    elif rps_outcome == 3:
        pass


def rps(player: Player, enemy: Enemy) -> tuple[int, int]:
    """
    Run one Rock-Paper-Scissors round.
    """

    valid_choices = list(VALID_RPS_CHOICES)
    prompt = RPS_MESSAGE

    if player.has_glock_with_a_switch:
        valid_choices.append(str(GLOCK))
        prompt = f'{RPS_MESSAGE}Enter {RED}"{GLOCK}"{RESET} for Glock with a Switch\n\n'

    player_rps_choice = input(prompt).strip()

    while player_rps_choice not in valid_choices:
        player_rps_choice = input(RPS_REPEAT_MESSAGE).strip()

    choice_num = int(player_rps_choice)
    enemy_rps_choice = enemy.rps_choice()

    rps_outcome = determine_rps_winner(choice_num, enemy_rps_choice)

    return rps_outcome, choice_num


def flee():
    """
    Display a message indicating that the player fled the battle.
    """

    print(f"\n{YELLOW}You fled the battle and returned to town.{RESET}")


def defeat():
    """
    Handle the player losing the battle.
    """

    print(f"\n{RED}{BOLD}Your health reached zero!")
    print(f"Game over.{RESET}")

    input("Press Enter to exit...")

    sys.exit()


def victory(player: Player, enemy: Enemy):
    """
    Handle the player winning the battle.
    """

    print()

    print(f"{GREEN}{BOLD}You defeated {enemy.name}!{RESET}")

    # Generate a random gold reward between 5 and 10.
    gold = random.randint(5, 10)

    print(f"You earned {YELLOW}{gold} gold{RESET}!")

    player.money += gold


#######################################################
# MAIN FUNCTION
#######################################################

def battle(player: Player):
    """
    Run one complete battle encounter.
    """

    # Create the enemy for this battle.
    enemy = Enemy(
        name="Clarg'ar",
        health=15,
        min_damage=1,
        max_damage=3
    )

    # Ask the player whether they want to fight or run.
    fight_run_choice = fight_or_run(player, enemy)

    fights_over = False
    winner = ""

    # Continue until the battle ends.
    while not fights_over:

        # Choice "1" means fight.
        if fight_run_choice == "1":

            # Play one RPS round.
            rps_outcome, player_rps_choice = rps(player, enemy)

            # Apply damage based on the result.
            handle_outcome(rps_outcome, player, enemy, player_rps_choice)

        # Choice "2" means run.
        elif fight_run_choice == "2":

            flee()

            fights_over = True
            break

        # Check whether either character has been defeated.
        fights_over, winner = check_if_win_or_dead(player, enemy)

        # Pause between rounds if the battle continues.
        if not fights_over:
            input("Press Enter to continue...")

    # Handle the final result.
    if winner == "player":
        victory(player, enemy)

    elif winner == "enemy":
        defeat()

    # Pause before returning to town.
    input("Press Enter to continue...")
