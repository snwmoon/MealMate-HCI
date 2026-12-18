<img align="right" src="MealMate/core/static/core/images/Logo.png" width="94" alt="MealMate logo">

# MealMate | Human–Computer Interaction

*Hanyang University · Python · Django · PostgreSQL · pgvector · JavaScript*

MealMate helps home cooks find new recipes that fit their dietary preferences, health concerns, and budget. Users can browse personalized suggestions, search by keyword, and rate recipes.

**Role** | Co-developed the frontend and backend in a three-person course project, with primary responsibility for frontend implementation.

## Design and development

- **Setting preferences** · Task analysis, personas, and low-fidelity prototypes informed the [step-by-step preference flow](MealMate/users/templates/users/pref_base.html) and [profile settings](MealMate/users/views.py).
- **Discovering meals** · After pilot users reported confusion about the page’s purpose, we [centered the search bar](MealMate/users/static/users/css/main.css) and added [Refresh Suggestions](MealMate/users/templates/users/main.html) so users could explore without entering a query.
- **Matching recipes** · The team’s [recommendation service](MealMate/recipes/services.py) combines preference and search embeddings, then uses cosine distance to find similar recipes. The [profile and rating service](MealMate/users/services.py) handles preferences and recipe feedback.

## Data

The original project used over 200,000 Food.com recipes, including ingredients and nutritional information. This source selection excludes datasets, deployment settings, and external API calls. The [encoder interface](MealMate/core/embeddings.py) expects a separately supplied local model.
