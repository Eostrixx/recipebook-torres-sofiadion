from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Recipe


def recipe_list(request):
    recipes = Recipe.objects.all()
    context = {"recipes": recipes}
    return render(request, 'recipe_list.html', context)   


@login_required
def recipe_detail(request, pk):
    context = {'recipe': Recipe.objects.get(pk=pk)}
    return render(request, 'recipe.html', context)
