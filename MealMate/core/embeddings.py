"""Local embedding interface for the portfolio source selection."""

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


def encode_text(text):
    """Use the same local encoder for profiles, queries, ingredients and recipes."""
    encoder = getattr(settings, "MEALMATE_LOCAL_ENCODER", None)
    if not callable(encoder):
        raise ImproperlyConfigured("A local text encoder is required for recommendations.")
    vector = encoder(text)
    if len(vector) != 1536:
        raise ValueError("The recipe and profile models expect 1536 dimensions.")
    return vector
