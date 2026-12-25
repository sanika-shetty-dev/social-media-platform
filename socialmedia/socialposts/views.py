from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Post, Comment, Like, Follow, Profile

def back(request):
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required(login_url='login')
def home(request, username=None):
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            Post.objects.create(user=request.user, content=content)
        return redirect('home')

    posts = Post.objects.all().order_by('-created_at')
    data = {}
    if username:
        person = get_object_or_404(User, username=username)
        posts = posts.filter(user=person)
        data = {
            'person': person,
            'profile': Profile.objects.get_or_create(user=person)[0],
            'is_following': Follow.objects.filter(follower=request.user, following=person).exists(),
        }
    data['posts'] = posts
    return render(request, 'home.html', data)

def auth_page(request, form_class, title):
    form = form_class(data=request.POST or None)
    if form.is_valid():
        user = form.save() if title == 'Register' else form.get_user()
        login(request, user)
        return redirect('home')
    return render(request, 'auth.html', {'form': form, 'title': title})

def register(request):
    return auth_page(request, UserCreationForm, 'Register')

def signin(request):
    return auth_page(request, AuthenticationForm, 'Login')

@require_POST
@login_required(login_url='login')
def comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get('content', '').strip()
    if content:
        Comment.objects.create(post=post, user=request.user, content=content)
    return back(request)

@require_POST
@login_required(login_url='login')
def like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    old = Like.objects.filter(post=post, user=request.user)
    if old.exists():
        old.delete()
    else:
        Like.objects.create(post=post, user=request.user)
    return back(request)

@require_POST
@login_required(login_url='login')
def follow(request, username):
    person = get_object_or_404(User, username=username)
    if person != request.user:
        old = Follow.objects.filter(follower=request.user, following=person)
        if old.exists():
            old.delete()
        else:
            Follow.objects.create(follower=request.user, following=person)
    return back(request)

@require_POST
@login_required(login_url='login')
def edit_bio(request):
    profile = Profile.objects.get_or_create(user=request.user)[0]
    profile.bio = request.POST.get('bio', '')
    profile.save()
    return back(request)