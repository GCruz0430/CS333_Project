from game import Game
from recipe import MENU
from ingredients import VALID_INGREDIENTS, get_all_ingredients

#Difficulty determines how many customers the player will serve.
DIFFICULTIES = {
    "easy": 5,
    "medium": 10,
    "hard": 20,
}

#Rules player can read before playing the game.
RULES = """
HOW TO PLAY
- Each customer orders a drink from the menu.
- Type the ingredients to make it, separated by commas.
  Order doesn't matter, but you need exactly the right ingredients.
- A perfect drink earns 5 points. One mistake (a missing or extra
  ingredient) earns 5 points. More than that earns nothing.
- Serve perfect drinks in a row to build a multiplier (+1 per drink,
  up to 10x). Any imperfect drink resets it.
- The shift ends after the last customer. Aim for a high score!
"""

#Display text for recipes
def format_menu(menu):
    lines = ["DRINK MENU"]
    for recipe in menu:
        ingredients = ", ".join(sorted(recipe.ingredients))
        lines.append(f"- {recipe.name}: {ingredients}")
    return "\n".join(lines)

def format_ingredients():
    #Display text for list of valid ingredients, by category
    lines = ["AVAILABLE INGREDIENTS"]
    for category, items in VALID_INGREDIENTS.items():
        lines.append(f"- {category.title()}: {', '.join(items)}")
    return "\n".join(lines)

#def choose_difficulty(input_fn=input, output_fn=print):
def choose_difficulty(input_fn=input, output_fn=print):
    #Script for asking player to choose the difficulty for their game
    while True:
        output_fn("\nChoose a difficulty:")
        for name, length in DIFFICULTIES.items():
            output_fn(f"  {name} ({length} customers)")
        choice = input_fn("> ").strip().lower()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        output_fn("Please type easy, medium, or hard.")

def play_game(shift_length, input_fn=input, output_fn=print):
    #Play game
    game = Game(MENU, shift_length)
    output_fn("\n" + format_ingredients())
    output_fn("\nThe cafe is open!")
    while not game.is_shift_over():
        number = game.score.drinks_served + 1
        output_fn(f"\nCustomer {number} of {shift_length}:")
        output_fn(game.customer.greeting())
        raw = input_fn("Ingredients (comma-separated): ")
        try:
            earned, reaction = game.serve(raw.split(","))
        except ValueError as error:
            output_fn(f"{error}. Try again.")
            continue
        output_fn(f"{reaction} (+{earned} points)")
    output_fn("\nThe shift is over!")
    output_fn(game.summary())

def main(input_fn=input, output_fn=print):
    print(get_all_ingredients())
    #Welcome message
    output_fn("Welcome to the Cafe!")
    while True:
        #Options menu
        output_fn("\n1. How to play")
        output_fn("2. View drink menu")
        output_fn("3. Start game")
        output_fn("4. Quit")
        choice = input_fn("> ").strip()

        #Direct program to separate CLIs for each choice
        if choice == "1":
            output_fn(RULES)
        elif choice == "2":
            output_fn("\n" + format_menu(MENU))
        elif choice == "3":
            shift_length = choose_difficulty(input_fn, output_fn)
            play_game(shift_length, input_fn, output_fn)
        elif choice == "4":
            output_fn("Thanks for playing!")
            return
        else:
            output_fn("Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()