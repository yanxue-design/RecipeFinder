# RecipeFinder

RecipeFinder is a Python application that recommends recipes based on ingredients users already have.

The goal of this project is to help users find recipes using available ingredients and reduce food waste.

## Features

- Search for recipes by entering available ingredients.
- Select common ingredients using quick selection buttons.
- Clear all selected ingredients with one click.
- Display the number of selected ingredients.
- Remove duplicate ingredients from user input.
- Automatically correct possible ingredient spelling mistakes.
- Calculate ingredient match percentages.
- Filter recipes by match percentage.
- Sort recipes by highest match, lowest match, or recipe name (A-Z).
- Display required and missing ingredients.
- Show cooking instructions for each recipe.
- Save and remove favorite recipes.
- View saved recipes on the My Favorites page.
- Provide feedback when no ingredients are entered or no recipes match.
- Use a simple web interface built with Streamlit.

## Technologies Used

- Python
- Streamlit
- Pandas
- RapidFuzz
- CSV

## System Requirements

- Python 3.14.2 (tested version)
- pip package manager
- A modern web browser
- Required Python packages listed in `requirements.txt`

## Project Structure

- `app.py` - Main Streamlit web application (Version 2).
- `recipe_logic.py` - Recipe matching and spelling correction logic.
- `recipes_CH.csv` - Expanded recipe dataset used by the web application.
- `main.py` - Original command-line application (Version 1).
- `recipes.csv` - Original recipe dataset used by the command-line version.
- `requirements.txt` - Required Python packages.
- `README.md` - User's guide and project overview.
- `LICENSE` - MIT License.
- `.gitignore` - Git ignore rules for local and unnecessary files.
- `docs/` - Project documentation and developer's guide.

## How to Run

### Version 2 - Web Application (Recommended)

1. Open a terminal and navigate to the RecipeFinder project folder.

2. Install the required Python packages:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

4. Open the local URL displayed in the terminal.

5. Select available ingredients using the quick selection buttons or enter ingredients separated by commas.

6. Click "Find Recipes" to view recipe recommendations.

### Version 1 - Command-Line Application

To run the original command-line version:

```bash
python3 main.py
```

## How to Use

### Step 1: Open the Application

After starting the Streamlit application, the ingredient selection page will appear. The Find Recipes and Clear All buttons are disabled until at least one ingredient is entered or selected.

![Initial State](docs/images/ingredient_selection.png)

### Step 2: Select Available Ingredients

Select ingredients using the quick selection buttons under Protein, Vegetables, and Grains & Dairy.

You can also enter additional ingredients in the Other ingredients field, separated by commas.

The ingredient counter updates automatically. Click Clear All if you want to reset your selections.

![Ingredients Selected](docs/images/ingredient_selection_selected.png)

### Step 3: Find Matching Recipes

Click Find Recipes to view recipe recommendations based on your available ingredients.

Each recipe displays a match percentage. You can filter recipes by match percentage or change the sorting order.

![Recipe Results](docs/images/recipe_results.png)

### Step 4: View Recipe Details

Click a recipe card to expand its details.

Each recipe displays:

- Required ingredients.
- Missing ingredients highlighted in orange.
- Match percentage.
- Step-by-step cooking instructions.

![Recipe Details](docs/images/recipe_details.png)

### Step 5: Save Favorite Recipes

Click the Save button to add a recipe to your favorites.

Return to the ingredient selection page and click My Favorites to view your saved recipes.

Click the Saved button to remove a recipe from your favorites.

![My Favorites](docs/images/my_favorites.png)

## Example

Input:

chiken, tomat

The application automatically corrects the spelling:

- chiken → chicken
- tomat → tomato

It then displays matching recipes with match percentages, missing ingredients, and cooking instructions.

## Troubleshooting

| Problem | Possible Solution |
| --- | --- |
| The application does not start. | Make sure Python is installed and install all required packages using `python3 -m pip install -r requirements.txt`. |
| The application does not open in the browser. | Copy the local URL displayed in the terminal and open it in your browser. |
| Find Recipes is disabled. | Select or enter at least one ingredient. |
| No matching recipes are found. | Try adding more ingredients or checking ingredient spelling. |
| No recipes appear after filtering. | Select All Recipes or choose a lower match percentage. |
| An ingredient is corrected incorrectly. | Return to the ingredient selection page and enter the correct ingredient name. |
| Saved recipes disappear after restarting the application. | Favorite recipes are only stored during the current session. |
| The command-line version displays an error when selecting a recipe. | Restart the program and enter a valid recipe number from the displayed list. |

## Known Limitations

- Recipe recommendations are limited to the current recipe dataset.
- Automatic spelling correction may occasionally recognize an ingredient incorrectly.
- Recipe match percentages are based on ingredient names, not quantities or measurements.
- Favorite recipes are only saved during the current session and are not available after restarting the application.
- The original command-line version requires a valid recipe number when selecting a recipe.
- The application has been tested on macOS with Python 3.14.2. Compatibility with other operating systems and Python versions has not been fully tested.

## Current Progress

The application currently includes an interactive Streamlit interface, ingredient selection, recipe matching, spelling correction, duplicate ingredient handling, match percentage filtering, sorting, and favorite recipe management.

## Future Improvements

- Expand the recipe dataset.
- Improve ingredient matching accuracy.
- Continue improving the user interface.
- Add more testing for different ingredient combinations.

## Developer's Guide

For information about the application architecture,
recipe matching algorithm, code structure, and known
limitations, see the [Developer's Guide](docs/DEVELOPER_GUIDE.md).

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.