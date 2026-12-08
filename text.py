from constants import (
    INN_PRICE,
    ROCK_PRICE,
    PAPER_PRICE,
    SCISSORS_PRICE,
    CROWN_PRICE,
    EXTRA_LIFE_PRICE,
    RED,
    GREEN,
    YELLOW,
    BLUE,
    MAGENTA,
    CYAN,
    BOLD,
    RESET,
)

###############################################
# GREETING
###############################################

GREETING_MESSAGE = f"""\
{CYAN}{BOLD}Hello, Traveler! Welcome to the world of Ur.{RESET}
This is a land of shopping and fighting.
What shall we call you in this strange land?

"""

GREETING_REPEAT = f"""\
{RED}Sorry, names here must be nonempty and contain only letters.
Spaces, numbers, and punctuation are not allowed.{RESET}

"""

###############################################
# WIZARD
###############################################

WIZARD_STATS_MESSAGE = f"""\
{MAGENTA}The wizard waves his hands and reveals your starting stats:{RESET}
"""

WIZARD_CHOICE_MESSAGE = f"""\
You may accept these stats, or ask the wizard to reroll them.

{RED}But beware...{RESET}
Each reroll will cost you one remaining letter.
If you run out of letters, you will cease to exist!
Your character's actual name remains unchanged.

Enter {GREEN}"1"{RESET} to keep these stats
Enter {YELLOW}"2"{RESET} to reroll

"""

VALID_WIZARD_CHOICES = ["1", "2"]

WIZARD_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter a valid option.{RESET}

Enter {GREEN}"1"{RESET} to keep these stats
Enter {YELLOW}"2"{RESET} to reroll

"""

WIZARD_REROLL_MESSAGE = f"""\
{MAGENTA}The wizard takes one of your remaining letters...{RESET}
"""

WIZARD_GAME_OVER_MESSAGE = f"""\
{RED}{BOLD}The wizard takes your final letter.

You have no letters left.
Without a name, you cease to exist.

GAME OVER{RESET}
"""

###############################################
# TOWN
###############################################

MAIN_SCREEN = f"""
{CYAN}{BOLD}~PLAYERNAME~{RESET}, what would you like to do?
Enter {YELLOW}"1"{RESET} for shopping
Enter {RED}"2"{RESET} for fighting
Enter {GREEN}"3"{RESET} for sleep
Enter {MAGENTA}"4"{RESET} for the Casino
Or type {RED}"exit"{RESET} if you are done with this nonsense!
"""

VALID_MAIN_CHOICES = ["1", "2", "3", "4", "exit"]

MAIN_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter a valid option.{RESET}
Enter {YELLOW}"1"{RESET} for shopping
Enter {RED}"2"{RESET} for fighting
Enter {GREEN}"3"{RESET} for sleep
Enter {MAGENTA}"4"{RESET} for the Casino
Or type {RED}"exit"{RESET} if you are done with this nonsense!
"""

###############################################
# FIGHT OR RUN
###############################################

FIGHT_RUN_MESSAGE = f"""\
You find yourself in an intense battle with {RED}{BOLD}~ENEMYNAME~{RESET}!
You have {GREEN}~HEALTH~{RESET} points of health.
What will you do?!
Enter {RED}"1"{RESET} to fight
Enter {YELLOW}"2"{RESET} to run

"""

VALID_FIGHT_RUN_CHOICES = ["1", "2"]

FIGHT_RUN_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter either "1" or "2".{RESET}

"""

###############################################
# ROCK, PAPER, SCISSORS
###############################################

RPS_MESSAGE = f"""\
{BOLD}You stand your ground and fight!{RESET}
Enter {BLUE}"1"{RESET} for Rock
Enter {BLUE}"2"{RESET} for Paper
Enter {BLUE}"3"{RESET} for Scissors

"""

VALID_RPS_CHOICES = ["1", "2", "3"]

RPS_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter either "1", "2", or "3".{RESET}

"""

###############################################
# INN
###############################################

INN_MESSAGE = f"""\
{CYAN}You enter a small inn.{RESET}
A room for the night costs {YELLOW}{INN_PRICE} gold{RESET}.
Would you like to rest?
Enter {GREEN}"1"{RESET} to stay the night
Enter {YELLOW}"2"{RESET} to leave the inn

"""

VALID_INN_CHOICES = ["1", "2"]

INN_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter either "1" or "2".{RESET}
Enter {GREEN}"1"{RESET} to stay the night
Enter {YELLOW}"2"{RESET} to leave the inn

"""

###############################################
# STORE
###############################################

STORE_MESSAGE = f"""\
{YELLOW}{BOLD}Welcome to the Rock, Paper, Scissors Emporium!{RESET}

What would you like to buy?

Enter {BLUE}"1"{RESET} for Weighted Rock             - {YELLOW}{ROCK_PRICE} gold{RESET}
Enter {BLUE}"2"{RESET} for Paper Armor               - {YELLOW}{PAPER_PRICE} gold{RESET}
Enter {BLUE}"3"{RESET} for Sharpened Scissors        - {YELLOW}{SCISSORS_PRICE} gold{RESET}
Enter {BLUE}"4"{RESET} for Extra Life                - {YELLOW}{EXTRA_LIFE_PRICE} gold{RESET}
Enter {BLUE}"5"{RESET} for Crown of the Three Hands  - {YELLOW}{CROWN_PRICE} gold{RESET}
Enter {RED}"6"{RESET} to leave the shop

"""

VALID_STORE_CHOICES = ["1", "2", "3", "4", "5", "6"]

STORE_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter a valid option.{RESET}

Enter {BLUE}"1"{RESET} for Weighted Rock
Enter {BLUE}"2"{RESET} for Paper Armor
Enter {BLUE}"3"{RESET} for Sharpened Scissors
Enter {BLUE}"4"{RESET} for Extra Life
Enter {BLUE}"5"{RESET} for Crown of the Three Hands
Enter {RED}"6"{RESET} to leave the shop

"""

###############################################
# CASINO
###############################################

CASINO_MESSAGE = f"""\
{MAGENTA}{BOLD}Welcome to the Casino!{RESET}

What game would you like to play?

Enter {YELLOW}"1"{RESET} for Slots - {YELLOW}5 gold{RESET}
Enter {YELLOW}"2"{RESET} for Chance Challenge - {YELLOW}20 gold{RESET}

Enter {RED}"3"{RESET} to leave the Casino
"""

VALID_CASINO_CHOICES = ["1", "2", "3"]

CASINO_REPEAT_MESSAGE = f"""\
{RED}Sorry, please enter a valid option.{RESET}

Enter {YELLOW}"1"{RESET} for Slots
Enter {YELLOW}"2"{RESET} for Chance Challenge
Enter {RED}"3"{RESET} to leave the Casino
"""