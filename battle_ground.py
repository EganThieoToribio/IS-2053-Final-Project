
# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# ============================================================

import sys
import random

from game_utils import Player, Enemy
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)
from constants import RPS_MAP


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """Check whether the battle has ended."""

    fights_over = False
    winner = ""

    if enemy.health <= 0:
        fights_over = True
        winner = "player"

    elif player.health <= 0 and player.lives <= 0:
        fights_over = True
        winner = "enemy"

    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """Ask the player whether they want to fight or run."""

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
    """Determine the winner of one Rock-Paper-Scissors round."""

    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    if player_rps_choice == enemy_rps_choice:
        print(f"You both chose {player_choice_text}")
        return 3

    elif (
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or
        (player_rps_choice == 2 and enemy_rps_choice == 1)
        or
        (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}"
        )
        return 1

    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy,
    player_move: int | None = None
):
    """Apply damage based on the result of an RPS round."""

    if rps_outcome == 1:

        # Calculate damage, including the player's item bonuses.
        dmg_amount = player.calculate_attack_damage(
            move_choice=player_move,
            won_round=True
        )

        print(f"You deal {dmg_amount} damage to the enemy!")
        enemy.take_damage(dmg_amount)

    elif rps_outcome == 2:

        # Calculate incoming damage after Paper Armor mitigation.
        incoming_damage = enemy.roll_damage()

        dmg_amount = player.calculate_damage_taken(incoming_damage)

        print(f"You take {dmg_amount} damage!")
        player.take_damage(dmg_amount)

    elif rps_outcome == 3:
        print("It's a draw! No damage was dealt.")


def rps(player: Player, enemy: Enemy) -> tuple[int, int | None]:
    """
    Run one Rock-Paper-Scissors round.

    Returns:
        (1, move) = Player wins.
        (2, move) = Enemy wins.
        (3, move) = Draw.
        (4, None) = Player selected the special ability.
    """

    # Check whether the player unlocked the special ability.
    if player.has_glock_with_a_switch:
        print(RPS_MESSAGE)
        print('Enter "4" for Special Ability')

        valid_choices = VALID_RPS_CHOICES + ["4"]

    else:
        print(RPS_MESSAGE)
        valid_choices = VALID_RPS_CHOICES

    # Ask the player to choose an option.
    player_rps_choice = input().strip()

    # Validate the player's choice.
    while player_rps_choice not in valid_choices:
        if player.has_glock_with_a_switch:
            print(RPS_REPEAT_MESSAGE)
        else:
            print("Please enter 1, 2, or 3.")

        player_rps_choice = input().strip()

    # Convert the player's choice to an integer.
    player_rps_choice = int(player_rps_choice)

    # Return 4 if the player selected the special ability.
    if player_rps_choice == 4:
        return 4, None

    # Generate the enemy's RPS choice.
    enemy_rps_choice = enemy.rps_choice()

    # Determine the winner.
    rps_outcome = determine_rps_winner(
        player_rps_choice,
        enemy_rps_choice
    )

    return rps_outcome, player_rps_choice


def flee():
    """Display a message indicating that the player fled."""

    print("\nYou fled the battle and returned to town.")


def defeat():
    """Handle the player losing the battle."""

    print("\nYour health reached zero!")
    print("Game over.")

    input("Press Enter to exit...")

    sys.exit()


def victory(player: Player, enemy: Enemy):
    """Handle the player winning the battle."""

    print()
    print(f"You defeated {enemy.name}!")

    gold = random.randint(5, 10)

    print(f"You earned {gold} gold!")

    player.money += gold


#######################################################
# SPECIAL ABILITY
#######################################################

def use_special_ability(player: Player, enemy: Enemy):
    """Activate the player's fictional special ability."""

    outcome = random.randint(1, 3)

    # Outcome 1: Success.
    if outcome == 1:
        print("Special Ability successful! You defeated the enemy!")
        enemy.take_damage(enemy.health)

    # Outcome 2: Failure.
    elif outcome == 2:
        incoming_damage = enemy.roll_damage() * 2

        damage = player.calculate_damage_taken(incoming_damage)

        print(f"Special Ability failed! You take {damage} damage!")
        player.take_damage(damage)

    # Outcome 3: No effect.
    else:
        print("The Special Ability had no effect!")


#######################################################
# MAIN FUNCTION
#######################################################

def battle(player: Player):
    """Run one complete battle encounter."""

    # Check whether the player can still battle.
    if not player.is_alive():
        defeat()
        return

    # Create the enemy for this battle.
    enemy = Enemy(
        name="Clarg'ar",
        health=15,
        min_damage=1,
        max_damage=3
    )

    # Ask the player whether they want to fight or run.
    fight_run_choice = fight_or_run(player, enemy)

    # Start by assuming the fight is still going.
    fights_over = False
    winner = ""

    # Continue until the battle ends.
    while not fights_over:

        # Choice "1" means fight.
        if fight_run_choice == "1":

            # Play one RPS round.
            rps_outcome, player_move = rps(player, enemy)

            # Check whether the player selected the special ability.
            if rps_outcome == 4:
                use_special_ability(player, enemy)

            # Otherwise, handle the normal RPS outcome.
            else:
                handle_outcome(
                    rps_outcome,
                    player,
                    enemy,
                    player_move
                )

        # Choice "2" means run.
        elif fight_run_choice == "2":

            flee()

            fights_over = True
            break

        # Check whether either character has reached zero health.
        fights_over, winner = check_if_win_or_dead(player, enemy)

        # Pause between rounds if the battle is still going.
        if not fights_over:
            input("Press Enter to continue...")

    # Handle the final result.
    if winner == "player":
        victory(player, enemy)

    elif winner == "enemy":
        defeat()

    # Pause before returning to town.
    input("Press Enter to continue...")
