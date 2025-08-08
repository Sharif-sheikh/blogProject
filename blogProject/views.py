from django.shortcuts import render, redirect
from posts.models import Post

def home(request):
    posts = Post.objects.all();
    return render(request, 'home.html', {'posts': posts})