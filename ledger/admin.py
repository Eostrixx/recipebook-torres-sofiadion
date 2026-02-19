from django.contrib import admin
from .models import Ingredient, Recipe, RecipeIngredient

class RecipeInLine(admin.TabularInline):
    model = RecipeIngredient

class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [RecipeInLine]


admin.site.register(Recipe, RecipeAdmin)
