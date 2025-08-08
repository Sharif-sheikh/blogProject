from django.shortcuts import render, redirect
from .forms import AuthorForm


# Create your views here.
def add_author(request):
    author = AuthorForm()
    if request.method == 'POST':
        author = AuthorForm(request.POST)
        if author.is_valid():
            author.save()
            redirect ('authors/add_author.html')
    else:
        author = AuthorForm()
   
       
    return render(request, 'authors/add_author.html', {'author': author})