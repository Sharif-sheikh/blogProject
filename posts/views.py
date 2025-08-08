from django.shortcuts import render, redirect
from .forms import PostForm
from .models import Post

# Create your views here.

def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            form = PostForm()
            return redirect('home') 
    else:
        form = PostForm()
    
    return render(request, 'posts/add_post.html', {'form': form})

def edit_post(request, id):
    post =Post.objects.get(pk=id)
    print(post.title)
    form = PostForm(instance=post)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home') 
    else:
        form = PostForm(instance=post)
    
    return render(request, 'posts/add_post.html', {'form': form})
def delete_post(request, id):
    post = Post.objects.get(pk=id)
    post.delete()
    
    return redirect('home') 
     