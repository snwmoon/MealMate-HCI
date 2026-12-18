from django.urls import path, include

urlpatterns = [
    path('user/', include('users.urls')),
    path('', include('core.urls')),
    path('recipe/', include('recipes.urls')),
]
