'''
Description: This program uses two classes, Dish and Cookbook, to manage 
a collection of recipes and their instructions.
'''

class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)
        print(f"Dish '{dish.dish_name}' added to the cookbook.")

    def display_cookbook(self):
        print("\n--- My Cookbook ---")
        for d in self.dishes:
            print(f"ID: {d.dish_id} | Name: {d.dish_name}")
            print(f"Ingredients: {d.ingredients}")
            print(f"Instructions: {d.instructions}\n" + "-"*20)

def main():
    my_kitchen = Cookbook()
    
    d1 = Dish(1, "Pasta", "Flour, Eggs, Water", "Boil water and cook dough.")
    d2 = Dish(2, "Salad", "Lettuce, Tomato, Olive Oil", "Mix all in a bowl.")
    
    my_kitchen.add_dish(d1)
    my_kitchen.add_dish(d2)
    my_kitchen.display_cookbook()

main()
 