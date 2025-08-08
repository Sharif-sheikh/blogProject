from django.shortcuts import render
from .forms import CategoryForm

# Create your views here.

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            form = CategoryForm()
            
    else:
        form = CategoryForm()
    
    return render(request, 'categories/add_category.html', {'form': form})