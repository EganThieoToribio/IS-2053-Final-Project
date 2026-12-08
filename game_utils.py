
import random

from constants import (
    ROCK_MIN_DAMAGE_BONUS,
    SCISSORS_MAX_DAMAGE_BONUS,
)

ROCK = 1
PAPER = 2
SCISSORS = 3
GLOCK = 4

MOVE_NAMES = {
    ROCK: "Rock",
    PAPER: "Paper",
    SCISSORS: "Scissors",
    GLOCK: "Special Ability",
}


def choice_name(choice: int) -> str:
    """Convert a numeric RPS choice into a readable move name."""
    return MOVE_NAMES.get(choice, "Unknown")


class Player:
    def __init__(
        self,
        name: str,
        max_health: int,
        money: int,
        min_damage: int,
        max_damage: int,
        lives: int,
    ):
        self.name = name
        self.max_health = max(1, max_health)
        self.health = self.max_health
        self.min_damage = max(0, min_damage)
        self.max_damage = max(self.min_damage, max_damage)
        self.lives = max(0, lives)
        self.money = max(0, money)

        self.has_weighted_rock = False
        self.has_paper_armor = False
        self.has_sharpened_scissors = False
        self.has_crown = False
        self.has_extra_life = False
        self.has_glock_with_a_switch = False

    def is_alive(self) -> bool:
        return self.health > 0 or self.lives > 0

    def take_damage(self, dmg: int):
        """Apply damage and use an available life if health reaches zero."""

        if dmg <= 0 or self.health <= 0:
            return

        self.health -= dmg

        if self.health <= 0:
            self.health = 0

            if self.lives > 0:
                self.lives -= 1
                self.refill_health()

                print("\nYou lost a life!")
                print(f"Remaining lives: {self.lives}")
                print("Your health has been restored!")

    def refill_health(self):
        """Restore health to its maximum value."""
        self.health = self.max_health

    def pay_gold(self, price: int) -> bool:
        """Deduct gold if affordable; returns True if payment succeeded."""

        if price < 0:
            return False

        if self.money >= price:
            self.money -= price
            return True

        return False

    def update_lives(self, extra: int):
        """Increase the player's available lives."""
        self.lives = max(0, self.lives + extra)

    def update_min_dmg(self, bonus: int):
        self.min_damage += bonus

        if self.min_damage < 0:
            self.min_damage = 0

        if self.max_damage < self.min_damage:
            self.max_damage = self.min_damage

    def update_max_dmg(self, bonus: int):
        self.max_damage += bonus

        if self.max_damage < self.min_damage:
            self.max_damage = self.min_damage

    def update_max_health(self, bonus: int):
        """Increase maximum health without changing current health."""

        self.max_health += bonus

        if self.max_health < 1:
            self.max_health = 1

        if self.health > self.max_health:
            self.health = self.max_health

    def roll_damage(self) -> int:
        """Roll base damage between min_damage and max_damage."""

        if self.max_damage <= self.min_damage:
            return self.min_damage

        return random.randint(self.min_damage, self.max_damage)

    def calculate_attack_damage(
        self,
        move_choice: int | None = None,
        won_round: bool = False
    ) -> int:
        """
        Calculate outgoing damage using base roll and owned items.
        """

        dmg = self.roll_damage()

        if move_choice == ROCK and self.has_weighted_rock:
            dmg += ROCK_MIN_DAMAGE_BONUS

        elif move_choice == SCISSORS and self.has_sharpened_scissors:
            dmg += SCISSORS_MAX_DAMAGE_BONUS

        if self.has_crown:
            dmg += 2

        return dmg

    def calculate_damage_taken(
        self,
        incoming_dmg: int,
        move_choice: int | None = None
    ) -> int:
        """
        Calculate damage actually taken after item mitigation.
        """

        if incoming_dmg <= 0:
            return 0

        reduced = incoming_dmg

        if self.has_paper_armor:
            reduced -= 2

        if reduced < 1:
            return 1

        return reduced


class Enemy:
    def __init__(
        self,
        name: str,
        health: int,
        min_damage: int,
        max_damage: int,
    ):
        self.name = name
        self.max_health = max(1, health)
        self.health = self.max_health
        self.min_damage = max(0, min_damage)
        self.max_damage = max(self.min_damage, max_damage)

    def is_alive(self) -> bool:
        return self.health > 0

    def rps_choice(self) -> int:
        return random.randint(ROCK, SCISSORS)

    def rps_choice_name(self, choice: int) -> str:
        return choice_name(choice)

    def roll_damage(self) -> int:
        if self.max_damage <= self.min_damage:
            return self.min_damage

        return random.randint(self.min_damage, self.max_damage)

    def take_damage(self, dmg: int):
        if dmg > 0:
            self.health -= dmg

            if self.health < 0:
                self.health = 0


if __name__ == "__main__":
    p = Player(
        "Hero",
        max_health=30,
        money=25,
        min_damage=4,
        max_damage=7,
        lives=1
    )

    e = Enemy(
        "Goblin",
        health=20,
        min_damage=3,
        max_damage=6
    )

    p.has_weighted_rock = True
    p.has_paper_armor = True

    enemy_move = e.rps_choice()
    atk = p.calculate_attack_damage(move_choice=ROCK)
    e.take_damage(atk)

    incoming = p.calculate_damage_taken(e.roll_damage(), move_choice=ROCK)
    p.take_damage(incoming)

    print(
        f"{p.name} used Rock ({atk} damage) against "
        f"{e.name}'s {choice_name(enemy_move)}."
    )

    print(f"Enemy HP: {e.health}/{e.max_health}")

    print(
        f"Player HP: {p.health}/{p.max_health}, "
        f"Lives: {p.lives}, Gold: {p.money}"
    )
