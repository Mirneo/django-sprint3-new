from django.shortcuts import render, get_object_or_404
from django.db.models.functions import Now

from .models import Category, Post

from .constants import POSTS_LIMIT


def get_published_posts(manager):
    return manager.filter(
        pub_date__lte=Now(),
        is_published=True,
        category__is_published=True,
    )


def index(request):
    posts = get_published_posts(Post.objects)[:POSTS_LIMIT]
    return render(request, 'blog/index.html', {'posts': posts})


def post_detail(request, post_id):
    post = get_object_or_404(
        get_published_posts(Post.objects),
        id=post_id,
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )

    posts = get_published_posts(category.posts)

    return render(
        request,
        'blog/category.html',
        {'category': category, 'posts': posts}
    )
