import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, enemy):
        enemy.health -= self.attack_power 
        print(f"{self.name} attacks {enemy.name} for {self.attack_power} damage!")
        if enemy.health <= 0:
            print(f"{enemy.name} has been defeated!")

    def heal(self):
        if self.health == self.max_health:
            print("Health is full! Turn wasted!")
        elif self.health < self.max_health:
            self.health += (self.max_health - self.health)
            print(f"{self.name}'s health has been restored to full:{self.health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Saber(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25) #super().__init___ calls the init method of base class - class Character

    def special_abilities(self, enemy):
        choice = input("Choose which ability to use: 1) Slash | 2) Parry - ")
        if choice == "1":
            self.slash(enemy)
        elif choice == "2":
            self.counter(enemy)
        else:
            print("Invalid choice, must enter 1 or 2")

    def slash(self, enemy):
        slash_power = self.attack_power * 2
        enemy.health -= slash_power
        print(f"{self.name} uses Slash on {enemy.name} for {slash_power} damage!")

    def counter(self, enemy):
        self.health += 15
        enemy.health -= self.attack_power
        print(f"{self.name} uses Counter to deflect {enemy.name}'s attack and counter for {self.attack_power} damage!")

# Mage class (inherits from Character)
class Lancer(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=15)

    def special_abilities(self, enemy):
        choice = input("Choose which ability to use: 1) Dash Attack | 2) Deflect - ")
        if choice == "1":
            self.dash_attack(enemy)
        elif choice == "2":
            self.deflect(enemy)
        else:
            print("Invalid choice, must enter 1 or 2")

    def dash_attack(self, enemy):
        dash_power = self.attack_power * random.randint(2, 4)
        enemy.health -= dash_power
        print(f"{self.name} uses Dash Attack on {enemy.name} for {dash_power} damage!")

    def deflect(self, enemy):
        self.health += 15
        print(f"{self.name} uses Deflect to block {enemy.name}'s attack!")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=10)

    def special_abilities(self, enemy):
        choice = input("Choose which ability to use: 1) Arrow Volley | 2) Charged Shot - ")
        if choice == "1":
            self.arrow_volley(enemy)
        elif choice == "2":
            self.charged_shot(enemy)
        else:
            print("Invalid choice, must enter 1 or 2")

    def arrow_volley(self, enemy):
        volley_power = self.attack_power * random.randint(3, 6)
        enemy.health -= volley_power
        print(f"{self.name} uses Arrow Volley on {enemy.name} for {volley_power} damage!")

    def charged_shot(self, enemy):
        charged_power = self.attack_power * 7
        enemy.health -= charged_power
        charged_damage = 10 * random.randint(1, 3)
        self.health -= charged_damage
        print(f"{self.name} uses Charged Shot on {enemy.name} for {charged_power} damage! Took {charged_damage} damage while charging.")

# Create Paladin class 
class Berserker(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=30)

    def special_abilities(self, enemy):
        choice = input("Choose which ability to use: 1) Berserker's Rage | 2) Barrage Attack - ")
        if choice == "1":
            self.rage_attack(enemy)
        elif choice == "2":
            self.barrage_attack(enemy)

    def rage_attack(self, enemy):
        rage_attack_damage = self.attack_power * 2
        enemy.health -= rage_attack_damage
        rage_self_damage = 10 * random.randint(1, 3)
        self.health -= rage_self_damage
        print(f"{self.name} uses Berserker's Rage on {enemy.name} for {rage_attack_damage:.0f} damage! Takes {rage_self_damage} damage while in Rage mode.")

    def barrage_attack(self, enemy):
        barrage_damage = self.attack_power / 3
        barrage_multi = barrage_damage * 4
        enemy.health -= barrage_multi
        print(f"{self.name} uses Barrage Attack on {enemy.name} for {barrage_damage:.0f} x 4 Total: {barrage_multi}!")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health:.0f}")

    def rage_regenerate(self):
        self.health += 30
        print(f"{self.name} regenerates 30 health! Current health: {self.health:.0f}")