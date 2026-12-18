from django.db.models import Avg, Count

from core.embeddings import encode_text
from recipes.models import Recipe, RecipeRating
from users.models import UserProfile


def generate_user_profile_embedding(user):
    """
    Generate embeddings for a user's profile preferences and health concerns, and store them in the `UserProfile` model.

    Args:
        user (User): The user instance for whom to generate the embeddings.
    """
    profile = UserProfile.objects.get(user=user)

    profile.health_concern_embedding = None

    # Generate user profile embedding
    budget_text = (
        f"{profile.budget.min_value}-{profile.budget.max_value}"
        if profile.budget else "No Budget"
    )
    preferences_text = (
        f"Cuisines: {profile.preferred_cuisines} "
        f"Diet: {profile.diet} "
        f"Health Concerns: {profile.health_concerns} "
        f"Budget: {budget_text}"
    )
    profile_embedding = encode_text(preferences_text)
    profile.embedding = profile_embedding

    # Generate health concern embedding if health concerns exist
    if profile.health_concerns:
        health_concerns_text = " ".join(profile.health_concerns)
        health_concern_embedding = encode_text(health_concerns_text)
        profile.health_concern_embedding = health_concern_embedding

    # Save the updated profile
    profile.save()


def handle_rating(user, recipe_id, rating_value=None):
    """
    Handles creating, updating, or retrieving a rating.

    Args:
        user (User): The user submitting the rating.
        recipe_id (int): The ID of the recipe being rated.
        rating_value (int, optional): The rating value to submit. If None, retrieves the rating.

    Returns:
        dict: {
            'success': bool,
            'message': str,
            'rating': RecipeRating or None,
            'average_rating': float or None,
            'rating_count': int,
        }
    """
    try:
        recipe = Recipe.objects.get(id=recipe_id)

        if rating_value is not None:
            # Create or update the rating
            rating, created = RecipeRating.objects.update_or_create(
                user=user,
                recipe=recipe,
                defaults={'rating': rating_value}
            )
            # Calculate average rating and count of ratings
            stats = RecipeRating.objects.filter(recipe=recipe).aggregate(
                avg_rating=Avg('rating'),
                rating_count=Count('id')
            )
            return {
                'success': True,
                'message': "Rating submitted successfully!" if created else "Rating updated successfully!",
                'rating': rating,
                'average_rating': stats['avg_rating'],
                'rating_count': stats['rating_count'],
            }

        # Retrieve existing rating
        rating = RecipeRating.objects.filter(user=user, recipe=recipe).first()
        stats = RecipeRating.objects.filter(recipe=recipe).aggregate(
            avg_rating=Avg('rating'),
            rating_count=Count('id')
        )
        return {
            'success': True,
            'message': "Rating retrieved successfully.",
            'rating': rating,
            'average_rating': stats['avg_rating'],
            'rating_count': stats['rating_count'],
        }

    except Recipe.DoesNotExist:
        return {
            'success': False,
            'message': "Recipe not found.",
            'rating': None,
            'average_rating': None,
            'rating_count': None,
        }
