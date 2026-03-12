from django.urls import path

from .views import recipe_list, recipe_detail, add_recipe, RecipeImageCreateView

urlpatterns = [
    path("recipes/list/", recipe_list, name="recipe_list"),
    path('recipe/<int:pk>/', recipe_detail, name="recipe_detail"),
    path("recipe/add", add_recipe, name="add_recipe"),
    path("recipe/<int:pk>/add_image/", RecipeImageCreateView.as_view(), name="add_image")
]
