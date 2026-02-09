from django.urls import path

from .views import recipe_list, recipe_one, recipe_two

urlpatterns = [
    path('recipes/list/', recipe_list),
    path('recipe/1/', recipe_one),
    path('recipe/2/', recipe_two),
]