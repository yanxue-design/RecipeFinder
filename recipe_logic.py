"""Core recipe matching module for RecipeFinder.

Loads recipes from a CSV file, normalizes user ingredients,
corrects possible spelling errors using fuzzy mathching,
calculates recipe match percentages, and returns ranked recipe recommendations.

This module is imported by the Streamlit application in app.py.
"""

import pandas as pd
from rapidfuzz import process, fuzz
from pathlib import Path

# Locate the dataset relative to this module
DATA_DIR = Path(__file__).parent

# Load recipes from the expanded dataset
recipes = pd.read_csv(DATA_DIR / "recipes_CH.csv")

# Remove leading and trailing whitespace from recipe names
recipes["name"] = recipes["name"].str.strip()

# Remove duplicate recipes by name and keep the first occurrence
recipes = recipes.drop_duplicates(
    subset=["name"],
    keep="first"
).reset_index(drop=True)

def find_recipes(ingredients, min_match=1):
    """Find and rank recipes based on available ingredients.

    Normalize user input, remove duplicate ingredients,
    correct possible spelling errors using fuzzy matching,
    and calculate recipe match percentages.

    Args:
        ingredients (str): Comma-separated ingredients entered
            or selected by the user.
        min_match (int or float): Minimum match percentage
            required for a recipe to be included. Defaults to 1.

    Returns:
        tuple: A pair containing:
            - recipe_results (list of dict): Matching recipes
              sorted by match percentage in descending order.
              Each dictionary contains the recipe name, match
              percentage, required ingredients, missing
              ingredients, and cooking instructions.
            - corrections (list of tuple): Pairs of original
              and corrected ingredient names.

        Returns two empty lists if no ingredients are provided.

    Raises:
        AttributeError: If ingredients does not support the
            split method.
        TypeError: If min_match cannot be compared with a
            numeric match percentage.
    """

    # Convert user input into a list
    ingredient_list = [
        item.strip().lower()
        for item in ingredients.split(",")
        if item.strip()
    ]

    # Remove duplicate ingredients
    ingredient_list = list(dict.fromkeys(ingredient_list))

    if not ingredient_list:
        return [], []

    # Get all ingredients from recipes
    # TODO: Cache the ingredient vocabulary for larger datasets.
    all_ingredients = []

    for index, row in recipes.iterrows():
        recipe_ingredients = row["ingredients"].split(",")

        for item in recipe_ingredients:
            item = item.strip().lower()

            if item not in all_ingredients:
                all_ingredients.append(item)

    # Correct possible spelling mistakes
    # GOTCHA: Similar ingredient names may be corrected incorrectly.
    corrected_ingredients = []
    corrections = []

    for item in ingredient_list:
        match = process.extractOne(
            item,
            all_ingredients,
            scorer=fuzz.ratio
        )

        if match and match[1] >= 80:  # Minimum similarity score
            corrected_ingredients.append(match[0])
            if item != match[0]:
                corrections.append((item, match[0]))
        else:
            corrected_ingredients.append(item)

    # Remove duplicate after spelling correction
    ingredient_list = list(dict.fromkeys(corrected_ingredients))

    # Find recipes based on matched ingredients
    recipe_results = []

    for index, row in recipes.iterrows():

        recipe_name = row["name"]

        recipe_ingredients = [
            item.strip().lower()
            for item in row["ingredients"].split(",")
        ]

        missing = []

        for item in recipe_ingredients:
            if item not in ingredient_list:
                missing.append(item)

        # Calculate match percentage
        total = len(recipe_ingredients)
        matched = total - len(missing)

        if total > 0:
            match_percentage = (matched / total) * 100
        else:
            match_percentage = 0

        # Filter low-percentage matches
        if match_percentage >= min_match:

            recipe_results.append({
                "name": recipe_name,
                "match": match_percentage,
                "ingredients": recipe_ingredients,
                "missing": missing,
                "instructions": row["instructions"]
            })

    # Sort recipes by match percentage
    recipe_results.sort(
        key=lambda recipe: recipe["match"],
        reverse=True
    )

    return recipe_results, corrections