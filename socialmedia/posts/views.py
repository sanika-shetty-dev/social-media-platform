from django.shortcuts import render, redirect
from .models import Post

def home(request):
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Post.objects.create(content=content)
        return redirect("/")

    posts = Post.objects.all().order_by("-id")
    return render(request, 'home.html', {"posts": posts})

# Create your views here.
