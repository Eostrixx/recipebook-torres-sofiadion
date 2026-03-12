from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Recipe
from .forms import RecipeForm


def recipe_list(request):
    recipes = Recipe.objects.all()
    context = {"recipes": recipes}
    return render(request, 'recipe_list.html', context)   


@login_required
def recipe_detail(request, pk):
    context = {'recipe': Recipe.objects.get(pk=pk)}
    return render(request, 'recipe.html', context)


@login_required
def add_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST)

        if form.is_valid():
            recipe = form.save()
            return redirect('recipe_detail', pk=recipe.pk)

    else:
        form = RecipeForm()

    return render(request, "add_recipe.html", {"form": form})
