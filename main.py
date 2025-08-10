from classes import * # This will import all classes in file classes.py

def create_character():
    print("Choose your character class:")
    print("1. Saber")
    print("2. Lancer")
    print("3. Archer") #Potential Class Add on
    print("4. Berserker")  #Potential Class Add on

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Saber(name)
    elif class_choice == '2':
        return Lancer(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Berserker(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Saber(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_abilities(wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health >70:
            wizard.regenerate()
            wizard.attack(player)
        elif wizard.health <= 70:
            print(f"{wizard.name} has entered rage mode! x6 Healing and Attacks x3!")
            wizard.rage_regenerate()
            wizard.attack(player)
            wizard.attack(player)
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated by {wizard.name}!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()