# RecipeFinder - Developer's Guide

**Author:** Yanxue Liu

**Course:** HCI 5840

**Semester:** Fall 2026

**Project Version:** Version 2

## 1. Project Overview

RecipeFinder is a Python application designed to help users find recipes based on ingredients they already have. The goal of this project is to simplify meal planning and reduce food waste by providing users with recipe recommendations based on their available ingredients.

The project was initially developed as a command-line application (Version 1). It was later expanded into an interactive web application (Version 2) using Streamlit to improve usability and the overall user experience.

The current web application separates the user interface from the core recipe matching logic. It uses Pandas for recipe data processing and RapidFuzz for ingredient spelling correction.

This developer's guide describes the software architecture, data structure, recipe matching algorithm, user interaction flow, known limitations, and future development opportunities.

For basic installation and usage instructions, see the [User's Guide](../README.md).

## 2. Implemented Features

### Version 1 - Command-Line Application

- Accept comma-separated ingredients from users.
- Normalize ingredient input and correct possible spelling errors.
- Calculate recipe match percentages.
- Rank recipes by match percentage.
- Display missing ingredients.
- Allow users to select a recipe and view its details.

### Version 2 - Streamlit Web Application

Version 2 extends the original application with the following features:

- Interactive ingredient selection and manual input.
- Ingredient counting and duplicate removal.
- Clear All functionality.
- Expanded recipe dataset.
- Automatic ingredient spelling correction.
- Recipe recommendations with match percentages.
- Recipe filtering and sorting.
- Expandable recipe cards with required ingredients, missing ingredients, and cooking instructions.
- Favorite recipe management using Streamlit session state.
- Navigation between ingredient selection, recipe results, and favorite recipes.
- Restoration of previously selected ingredients when returning to the search page.
- Custom CSS styling to improve the visual layout and user experience.

## 3. Software Architecture

RecipeFinder Version 2 separates the user interface, recipe matching logic, and recipe data into different files. This structure makes the application easier to understand, maintain, and extend.

### 3.1 Main Components

| File | Responsibility |
| --- | --- |
| `app.py` | Manages the Streamlit user interface, ingredient input, navigation, recipe results, filtering, sorting, and favorite recipes. |
| `recipe_logic.py` | Handles ingredient normalization, spelling correction, recipe matching, and match percentage calculations. |
| `recipes_CH.csv` | Stores the expanded recipe dataset used by Version 2. |
| `main.py` | Contains the original standalone command-line application. |
| `recipes.csv` | Stores the original recipe dataset used by Version 1. |
| `requirements.txt` | Defines the required third-party Python packages. |

### 3.2 Architecture Diagram

The following diagram illustrates the relationship between the main components of the application.

```mermaid
flowchart TD
    A[User] --> B[app.py - Streamlit Interface]
    B --> C[recipe_logic.py - Recipe Matching]
    C --> D[recipes_CH.csv]
    D --> C
    C --> B
    B --> E[Recipe Recommendations]
    B <--> F[Streamlit Session State]

    G[Command-Line User] --> H[main.py - Version 1]
    H <--> I[recipes.csv]
    H --> J[Terminal Output]
```

### 3.3 Design Approach

The web application uses a modular structure to separate user interface code from recipe matching logic. The `app.py` module imports the `find_recipes()` function from `recipe_logic.py`.

Recipe data is stored in CSV files rather than a database. Streamlit session state is used to manage page navigation, ingredient selections, search results, and favorite recipes during a user session.

The original command-line version remains independent of the Streamlit application and uses its own recipe dataset.

## 4. Installation and Setup

### 4.1 Development Environment

The application was developed and tested in the following environment:

| Component | Version or Environment |
| --- | --- |
| Operating System | macOS |
| Code Editor | Visual Studio Code |
| Python | 3.14.2 |
| Streamlit | 1.66.1 |
| Pandas | 3.0.2 |
| RapidFuzz | 3.14.6 |

### 4.2 Dependencies

All required third-party Python packages are listed in `requirements.txt`.

Developers can install the dependencies by following the installation instructions in the [User's Guide](../README.md).

The application also uses the Python standard library modules `re`, `html`, and `pathlib`, which do not require additional installation.

### 4.3 Configuration

RecipeFinder runs locally and reads recipe data directly from CSV files.

No external database, API key, user account, or administrator privileges are required.

Both `app.py` and `main.py` should be kept in the project root directory with their corresponding CSV datasets.

### 4.4 Development Notes

- The main entry point for Version 2 is `app.py`.
- The original command-line version can be run using `main.py`.
- A Python virtual environment is recommended to isolate project dependencies.
- The `.gitignore` file excludes temporary files, Python cache files, and archived project files.
- Compatibility with other Python versions and operating systems has not been tested.

## 5. Dataset Structure

### 5.1 Recipe Data Files

RecipeFinder uses CSV files to store recipe data.

| File | Description |
| --- | --- |
| `recipes.csv` | Original recipe dataset used by the command-line application (Version 1). |
| `recipes_CH.csv` | Expanded recipe dataset used by the Streamlit web application (Version 2). |

### 5.2 Data Fields

The web application uses the following recipe data fields:

| Field | Data Type | Description |
| --- | --- | --- |
| `name` | String | Name of the recipe. |
| `ingredients` | String | Required ingredients separated by commas. |
| `instructions` | String | Cooking instructions for the recipe. |

### 5.3 Data Loading and Cleaning

In `recipe_logic.py`, the recipe dataset is loaded using `pandas.read_csv()`.

The application performs the following data preparation steps:

- Locate the CSV file relative to the Python module using `pathlib`.
- Remove leading and trailing whitespace from recipe names.
- Remove duplicate recipes based on their names.
- Keep the first occurrence of each duplicate recipe.
- Split ingredient strings into individual ingredients during recipe matching.
- Convert ingredient names to lowercase and remove extra whitespace.

### 5.4 Adding New Recipes

Developers can expand the web application's dataset by adding new rows to `recipes_CH.csv`.

Each new recipe should include a recipe name, required ingredients, and cooking instructions.

Ingredient names should be consistent with the existing dataset to improve matching accuracy. Ingredients should be separated by commas, and CSV fields containing commas should be enclosed in double quotes.

After updating the dataset, restart the application and test the new recipes using different ingredient combinations.

## 6. User Interaction and Code Walkthrough

This section explains how user interactions are handled by the application and how data flows between the user interface and the recipe matching logic.

### 6.1 User Interaction Flow

The main user interaction flow in Version 2 consists of the following steps:

1. Select available ingredients or manually enter additional ingredients.
2. Click the Find Recipes button.
3. View recommended recipes and their match percentages.
4. Filter or sort recipe recommendations.
5. Expand a recipe to view required ingredients, missing ingredients, and cooking instructions.
6. Save favorite recipes if desired.
7. Return to the ingredient selection page or view saved recipes in My Favorites.

The following diagram illustrates the main user interaction flow.

```mermaid
flowchart TD
    A[Ingredient Selection] --> B[Find Recipes]
    B --> C[Process Ingredients]
    C --> D[Recipe Matching]
    D --> E[Recipe Results]
    E --> F[Filter and Sort]
    F --> G[View Recipe Details]
    G --> H[Save Favorite Recipe]
    E --> A
    A <--> I[My Favorites]
```

The user interface is implemented in `app.py`, while ingredient spelling correction and recipe matching are handled by `recipe_logic.py`.

### 6.2 Ingredient Input and Processing

Ingredient selection and input processing are implemented in `app.py`.

The `ingredients_options` dictionary organizes common ingredients into three categories: Protein, Vegetables, and Grains & Dairy.

The application uses `st.pills()` to allow users to select multiple ingredients and `st.text_input()` to enter additional ingredients manually.

Before searching for recipes, the application processes the input through the following steps:

1. Collect ingredients selected through the quick selection buttons.
2. Split manually entered ingredients by commas.
3. Remove leading and trailing whitespace.
4. Combine selected and manually entered ingredients.
5. Convert ingredient names to lowercase.
6. Remove duplicate ingredients using `dict.fromkeys()`.
7. Convert the ingredient list into a comma-separated string.

The application displays the number of selected ingredients and disables the Find Recipes and Clear All buttons when no ingredients are available.

The `clear_ingredients()` function resets all selected ingredients and manual input in Streamlit session state.

When the user clicks Find Recipes, the processed ingredient string is passed to the `find_recipes()` function in `recipe_logic.py`.

The function returns matching recipes and ingredient spelling corrections, which are stored in Streamlit session state for display on the results page.

#### Ingredient Selection Screenshots

The following screenshots show the initial state and the state after selecting ingredients.

| Initial State | Ingredients Selected |
| --- | --- |
| ![Initial State](images/ingredient_selection.png) | ![Ingredients Selected](images/ingredient_selection_selected.png) |

*Figure 1. Ingredient selection before and after user interaction.*

In the initial state, the Find Recipes and Clear All buttons are disabled. After ingredients are selected, both buttons become enabled, and the ingredient counter is updated.

### 6.3 Ingredient Spelling Correction

Ingredient spelling correction is implemented within the `find_recipes()` function in `recipe_logic.py` using the RapidFuzz library.

The spelling correction process consists of the following steps:

1. Collect all unique ingredient names from the recipe dataset.
2. Compare each user-entered ingredient against the available ingredient vocabulary.
3. Use `process.extractOne()` with `fuzz.ratio` to identify the most similar ingredient name.
4. Accept the matched ingredient if its similarity score is 80 or higher.
5. Keep the original input if the similarity score is below 80 or no match is found.
6. Remove duplicate ingredients after spelling correction.
7. Return the spelling corrections together with the recipe recommendations.

For example:

| User Input | Corrected Ingredient |
| --- | --- |
| chiken | chicken |
| tomat | tomato |
| eggs | egg |

The original and corrected ingredient names are stored as pairs in the `corrections` list.

In `app.py`, the application displays these corrections on the recipe results page using `st.caption()`.

The current similarity threshold is set to 80. Although fuzzy matching improves input flexibility, similar ingredient names may occasionally be corrected incorrectly.

### 6.4 Recipe Matching Algorithm

The core recipe matching algorithm is implemented in the `find_recipes()` function in `recipe_logic.py`.

After ingredient normalization and spelling correction, the function compares the user's available ingredients with the required ingredients of each recipe.

The matching process consists of the following steps:

1. Iterate through the recipe dataset using `recipes.iterrows()`.
2. Split and normalize the required ingredients for each recipe.
3. Compare the required ingredients with the user's ingredient list.
4. Identify and store missing ingredients.
5. Calculate the number of matched ingredients.
6. Calculate the recipe match percentage.
7. Include recipes that meet the minimum match threshold.
8. Sort the matching recipes by match percentage in descending order.

The match percentage is calculated using the following formula:

**Match Percentage = (Matched Ingredients / Total Required Ingredients) × 100**

For example, if a recipe requires four ingredients and the user has two of them, the match percentage is 50%.

The default `min_match` parameter in `find_recipes()` is set to 1. This allows recipes with low match percentages to be included in the recommendations while excluding recipes with a match percentage of zero.

Each recommended recipe is represented as a dictionary containing the following fields:

| Key | Description |
| --- | --- |
| `name` | Recipe name. |
| `match` | Calculated match percentage. |
| `ingredients` | List of required ingredients. |
| `missing` | List of missing ingredients. |
| `instructions` | Cooking instructions. |

The `find_recipes()` function returns two lists as a tuple: the ranked recipe results and the ingredient spelling corrections.

These results are passed back to `app.py` for display in the Streamlit interface.

### 6.5 Recipe Results, Filtering, and Sorting

The recipe results page is implemented in `app.py`.

After the `find_recipes()` function returns the matching recipes and spelling corrections, the application stores them in `st.session_state.search_results` and `st.session_state.search_corrections`.

The application displays the total number of matching recipes and any ingredient spelling corrections.

![Recipe Results](images/recipe_results.png)

*Figure 2. Recipe recommendations with match percentages, filtering, and sorting options.*

In this example, the user selects four ingredients: chicken, eggs, tomato, and pasta. The application returns 18 matching recipes and displays them in descending order by match percentage.

#### Filtering

The application uses `st.selectbox()` to provide four filtering options:

- All Recipes
- 50% or higher
- 70% or higher
- 90% or higher

The application creates a copy of the original search results and uses list comprehensions to filter recipes based on the selected match percentage.

This allows users to change the filter without modifying the original search results or running the recipe matching algorithm again.

#### Sorting

The application provides three sorting options:

| Option | Sorting Method |
| --- | --- |
| Highest Match | Match percentage in descending order. |
| Lowest Match | Match percentage in ascending order. |
| Recipe Name (A-Z) | Recipe name in alphabetical order. |

Sorting is implemented using the Python `sort()` method with lambda functions.

#### Recipe Display

Each recommended recipe is displayed using `st.expander()`, allowing users to expand or collapse recipe details.

Each recipe card includes:

- Recipe name.
- Match percentage.
- Required ingredients.
- Missing ingredients.
- Numbered cooking instructions.
- Save or remove favorite recipe button.

![Recipe Details](images/recipe_details.png)

*Figure 3. Expanded recipe card showing required ingredients, missing ingredients, cooking instructions, and the Save button.*

In this example, Tomato Egg Stir Fry has a 50% match because the user has two of the four required ingredients. The missing ingredients, salt and oil, are highlighted in orange.

The `display_ingredient_chips()` function displays ingredients as comma-separated text and highlights missing ingredients in orange.

Regular expressions from the `re` module and the `enumerate()` function are used to display cooking instructions as numbered steps.

If no matching recipes are found, the application displays a warning message using `st.warning()`.

### 6.6 Favorite Recipe Management

The favorite recipe functionality is implemented in `app.py` using Streamlit session state.

Favorite recipes are stored in the `st.session_state.favorites` dictionary, where each recipe name is used as a key and the corresponding recipe dictionary is stored as its value.

#### Saving Recipes

When the user clicks the Save button on a recipe card, the application:

1. Retrieves the recipe name.
2. Creates a copy of the recipe dictionary using `recipe.copy()`.
3. Stores the recipe in `st.session_state.favorites`.
4. Calls `st.rerun()` to update the user interface.

The button changes from Save to Saved to provide visual feedback.

#### Removing Recipes

Users can remove saved recipes from either the recipe results page or the My Favorites page.

The application removes the corresponding recipe from the favorites dictionary using the `del` statement and calls `st.rerun()` to refresh the interface.

#### My Favorites Page

The My Favorites page displays the total number of saved recipes.

Each saved recipe is displayed using `st.expander()` and includes:

- Recipe name.
- Required ingredients.
- Numbered cooking instructions.
- A button to remove the recipe from favorites.

If no recipes have been saved, the application displays an informational message using `st.info()`.

![My Favorites](images/my_favorites.png)

*Figure 4. My Favorites page displaying saved recipes and recipe details.*

In this example, the user has saved two recipes: Tomato Egg Stir Fry and Tomato Pasta. Users can expand saved recipes to view their required ingredients and cooking instructions. The Saved button indicates that the recipe has already been added to favorites.

#### Storage Limitation

Favorite recipes are stored temporarily in Streamlit session state rather than in a permanent database or local file.

Saved recipes remain available during the current user session but are not preserved across new sessions.

### 6.7 Navigation and Session State

Page navigation and application state management are implemented in `app.py` using `st.session_state`.

The application has three main page states:

| Page State | Description |
| --- | --- |
| `search` | Ingredient selection and manual input page. |
| `results` | Recipe recommendations and recipe details page. |
| `favorites` | Saved favorite recipes page. |

The current page is controlled by `st.session_state.page`. The default page is `search`.

#### Navigation Functions

| Function | Responsibility |
| --- | --- |
| `go_to_search()` | Returns to the ingredient selection page and restores previously selected and manually entered ingredients. |
| `go_to_favorites()` | Navigates to the My Favorites page and preserves ingredient selections when leaving the search page. |
| `clear_ingredients()` | Resets selected ingredients and manual input. |

#### Session State Variables

The application uses the following session state variables:

| Variable | Purpose |
| --- | --- |
| `page` | Tracks the current page. |
| `favorites` | Stores saved recipe dictionaries. |
| `search_results` | Stores recipe recommendations. |
| `search_corrections` | Stores ingredient spelling corrections. |
| `saved_ingredients` | Preserves previously selected ingredients by category. |
| `saved_manual_ingredients` | Preserves manually entered ingredients. |
| `manual_ingredients` | Stores the current manual ingredient input. |

Streamlit reruns the application script in response to user interactions. Session state allows the application to preserve relevant data between reruns.

The application uses button callbacks and `st.rerun()` to manage navigation and update the interface.

This approach allows users to return to the ingredient selection page without entering the same ingredients again, improving the overall user experience.

## 7. Known Issues and Limitations

Although RecipeFinder provides the main planned functionality, the current version has several known limitations.

### 7.1 Ingredient Matching

- Fuzzy matching may occasionally correct similar ingredient names incorrectly.
- Ingredient matching accuracy depends on the consistency of ingredient names in the recipe dataset.
- The application matches ingredient names but does not consider ingredient quantities or measurements.

### 7.2 Recipe Dataset

- Recipe recommendations are limited to the recipes stored in the CSV dataset.
- New recipes must be added to the CSV file manually.
- The ingredient vocabulary is collected from the dataset each time a recipe search is performed, which may affect performance with larger datasets.

### 7.3 Favorite Recipe Storage

- Favorite recipes are stored temporarily in Streamlit session state.
- Saved recipes are not preserved across new user sessions.
- The application does not currently use a permanent database or user accounts.

### 7.4 Command-Line Input Validation

- The original command-line version requires users to enter a valid positive recipe number.
- Non-numeric input or out-of-range recipe numbers may cause runtime errors.
- Workaround: Restart the program and enter a valid recipe number from the displayed list.
- Potential fix: Add input validation, range checking, and exception handling before accessing the selected recipe.

### 7.5 User Interface and Compatibility

- Custom CSS depends on Streamlit's internal interface structure and may require adjustments after future Streamlit updates.
- Compatibility with other operating systems and Python versions has not been fully tested.
- Additional testing is needed for different screen sizes and ingredient combinations.

Known limitations and potential improvements are also documented through `GOTCHA` and `TODO` comments in the source code.

## 8. Future Work

The following improvements could be considered for future versions of RecipeFinder:

### 8.1 Recipe Matching Improvements

- Improve ingredient matching accuracy.
- Support ingredient synonyms and alternative ingredient names.
- Consider ingredient quantities and measurements when calculating recipe match percentages.

### 8.2 Dataset Expansion and Performance

- Expand the recipe dataset to include more cuisines and dietary preferences.
- Cache the ingredient vocabulary to reduce repeated data processing.
- Consider using a database if the recipe dataset becomes significantly larger.

### 8.3 Persistent Favorite Recipes

- Implement permanent storage for favorite recipes.
- Allow users to access saved recipes across different sessions.

### 8.4 User Interface and User Experience

- Continue improving the visual design and usability of the web application.
- Improve responsive layouts for different screen sizes.
- Add more accessibility features.

### 8.5 Testing and Error Handling

- Improve input validation and error handling in the command-line version.
- Add automated tests for the recipe matching algorithm.
- Test more ingredient combinations and spelling variations.
- Test compatibility across different operating systems and Python versions.

These improvements are intended for future development and are not part of the current Version 2 implementation.
