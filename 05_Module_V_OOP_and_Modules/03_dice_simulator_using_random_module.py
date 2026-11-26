import random


class Die:
    def __init__(self, sides=6):
        if sides < 2:
            raise ValueError("A die must have at least 2 sides.")
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)


class DiceSimulator:
    def __init__(self):
        self.__history = []

    def roll_dice(self, count=1, sides=6):
        if count < 1:
            raise ValueError("Number of dice must be at least 1.")
        die = Die(sides)
        outcomes = [die.roll() for _ in range(count)]
        total = sum(outcomes)
        self.__history.append(
            {"count": count, "sides": sides, "outcomes": outcomes, "total": total}
        )
        return outcomes, total

    def show_statistics(self):
        if not self.__history:
            print("No rolls recorded yet.")
            return

        print("\n--- Roll History and Statistics ---")
        frequency = {}
        for idx, entry in enumerate(self.__history, start=1):
            print(
                f"Roll {idx}: {entry['count']}d{entry['sides']} -> "
                f"Faces: {entry['outcomes']} | Sum: {entry['total']}"
            )
            for face in entry["outcomes"]:
                frequency[face] = frequency.get(face, 0) + 1

        print("\nFace Value Frequencies:")
        for face_val, count in sorted(frequency.items()):
            print(f"  Face {face_val}: {count} time(s)")


simulator = DiceSimulator()

while True:
    print("\n--- Dice Simulator Menu ---")
    print("1. Roll Single 6-Sided Die")
    print("2. Roll Pair of 6-Sided Dice")
    print("3. Roll Custom Dice (N Dice with M Sides)")
    print("4. View Roll History and Frequencies")
    print("5. Exit")

    choice = input("Select an option (1-5): ").strip()

    try:
        if choice == "1":
            faces, total_val = simulator.roll_dice(1, 6)
            print(f"Rolled 1d6 -> Result: {faces[0]}")

        elif choice == "2":
            faces, total_val = simulator.roll_dice(2, 6)
            print(f"Rolled 2d6 -> Faces: {faces}, Total: {total_val}")

        elif choice == "3":
            dice_count = int(input("Enter number of dice to roll: "))
            dice_sides = int(input("Enter number of sides per die: "))
            faces, total_val = simulator.roll_dice(dice_count, dice_sides)
            print(f"Rolled {dice_count}d{dice_sides} -> Faces: {faces}, Total: {total_val}")

        elif choice == "4":
            simulator.show_statistics()

        elif choice == "5":
            print("Exiting Dice Simulator.")
            break

        else:
            print("Invalid option. Select 1 to 5.")

    except ValueError as err:
        print(f"Simulation Error: {err}")
