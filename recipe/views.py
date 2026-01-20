from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe

# Create your views here.

def recipes(request):
    if request.method == 'POST':
        data = request.POST
        recipe_image = request.FILES.get('recipe_image')
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')

        Recipe.objects.create(
            recipe_name = recipe_name,
            recipe_image = recipe_image,
            recipe_description = recipe_description,
        )
        return redirect('/')
    
    queryset = Recipe.objects.all()
    if request.GET.get('search'):
        queryset = queryset.filter(recipe_name__icontains = request.GET.get('search'))

    return render(request, 'recipe/recipes.html', {'recipes':queryset})

def delete_recipe(request, id):
    if request.method == 'POST':
        recipe = get_object_or_404(Recipe, id=id)
        recipe.delete()
        return redirect('/')
    
def update_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == 'POST':
        data = request.POST
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')
        recipe_image = request.FILES.get('recipe_image')

        recipe.recipe_name = recipe_name
        recipe.recipe_description = recipe_description
        
        if recipe_image:
            recipe.recipe_image = recipe_image
        recipe.save()
        return redirect('/')
    return render(request, 'recipe/update_recipe.html', {'recipe':recipe})

    








    
