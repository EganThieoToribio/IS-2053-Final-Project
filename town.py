# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
from constants import YELLOW, GREEN, BLUE, CYAN, BOLD, RESET
from text import (
    MAIN_SCREEN,
    VALID_MAIN_CHOICES,
    MAIN_REPEAT_MESSAGE
)

from game_utils import Player


def display_stats(player: Player):
    """
    Display the player's current statistics and inventory.

    The function should display:
    - current gold
    - current health
    - minimum damage
    - maximum damage

    If at least one item is owned, display an INVENTORY heading
    followed by only the items whose ownership flags are True.
    If no items are owned, do not display the INVENTORY heading.
    Displaying information must not change any player attributes.

    The inventory should display each item the player currently owns:
    - Weighted Rock
    - Paper Armor
    - Sharpened Scissors
    - Crown of the Three Hands

    After displaying the player's information, pause until the
    player presses Enter.

    Args:
        player: The Player object representing the current player.
    """

    # Display the player's current stats.
    # HINT: Look at the attributes available in the Player class.
    print(f"Money:      {YELLOW}{player.money}{RESET}")
    print(f"Health:     {GREEN}{player.health}/{player.max_health}{RESET}")
    print(f"Min Damage: {BLUE}{player.min_damage}{RESET}")
    print(f"Max Damage: {BLUE}{player.max_damage}{RESET}")
    # Only display INVENTORY if the player owns at least one item.
    #
    # HINT:
    # Use "or" to check the player's item attributes.
    if (player.has_weighted_rock or player.has_paper_armor or player.has_sharpened_scissors or player.has_crown):
        print(f"\n{CYAN}{BOLD}INVENTORY:{RESET}")

        # Check each item separately.
        # If the player owns it, display its name.

        if player.has_weighted_rock:
            print(f"- {BLUE}Weighted Rock{RESET}")

        if player.has_paper_armor:
            print("- {BLUE}Paper Armor{RESET}")

        if player.has_sharpened_scissors:
            print("- {BLUE}Sharpened Scissors{RESET}")

        if player.has_crown:
            print("- {YELLOW}{BOLD}Crown of the Three Hands{ERSET}")

    # Pause before returning to the town menu.
    input("\nPress Enter to continue...")


def chose_what_to_do(player: Player) -> str:
    """
    Display the main town menu and ask the player what they want to do.

    The function should:
    1. Display the player's current statistics and inventory using
       display_stats().
    2. Display the main menu.
    3. Include the player's name in the main menu message.
    4. Ask the player to choose an action.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.

    Returns:
        The validated choice as a string:
        - "1" for shopping
        - "2" for fighting
        - "3" for resting
        - "exit" for quitting
    """

    # First, display the player's stats and inventory.
    display_stats(player)

    # MAIN_SCREEN contains the placeholder:
    # ~PLAYERNAME~
    #
    # Replace it with the player's actual name.
    #
    # HINT:
    # my_string.replace("old text", "new text")
    main_message = MAIN_SCREEN.replace("~PLAYERNAME~", player.name)

    # Display the menu and get the player's choice.
    game_state = input(main_message)

    # Validate the player's choice.
    while game_state not in VALID_MAIN_CHOICES:
        game_state = input(MAIN_REPEAT_MESSAGE)

    # Return the validated choice to game.py.
    return game_state