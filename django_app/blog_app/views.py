from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Post, Category, Profile
from .forms import RegisterForm, LoginForm, PostForm, ProfileForm


def home(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    return render(request, 'blog_app/blog_page.html', {'posts': posts, 'categories': categories})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog_app/post_detail.html', {'post': post})


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('blog_app:post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog_app/post_form.html', {'form': form, 'title': 'New Post'})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user != post.author:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('blog_app:post_detail', pk=post.pk)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('blog_app:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog_app/post_form.html', {'form': form, 'title': 'Edit Post'})


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user != post.author:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('blog_app:post_detail', pk=post.pk)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully!')
        return redirect('blog_app:home')
    return render(request, 'blog_app/post_delete.html', {'post': post})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('blog_app:home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! You can now log in.')
            return redirect('blog_app:login')
    else:
        form = RegisterForm()
    return render(request, 'blog_app/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('blog_app:home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('blog_app:home')
    else:
        form = LoginForm()
    return render(request, 'blog_app/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('blog_app:home')


def profile_view(request, username):
    from django.contrib.auth.models import User
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user)
    return render(request, 'blog_app/profile.html', {'profile_user': user, 'posts': posts})


@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated!')
            return redirect('blog_app:profile', username=request.user.username)
    else:
        form = ProfileForm(instance=request.user.profile)
    return render(request, 'blog_app/profile_edit.html', {'form': form})


def search(request):
    query = request.GET.get('q', '')
    posts = Post.objects.filter(
        Q(title__icontains=query) | Q(content__icontains=query)
    ) if query else Post.objects.none()
    return render(request, 'blog_app/search_results.html', {'posts': posts, 'query': query})


def category_posts(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'blog_app/category_posts.html', {'category': category, 'posts': posts, 'categories': categories})