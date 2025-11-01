from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Category, Comment, Skill, Profile


def home(request):
    """Главная страница с информацией о программисте"""
    # Получаем последние посты
    recent_posts = Post.objects.filter(published=True)[:3]
    
    # Получаем навыки
    skills = Skill.objects.all()
    
    # Получаем профиль (если есть)
    try:
        profile = Profile.objects.get(user__username='kirill')
    except Profile.DoesNotExist:
        profile = None
    
    context = {
        'recent_posts': recent_posts,
        'skills': skills,
        'profile': profile,
    }
    return render(request, 'blog/home.html', context)


def blog_list(request):
    """Список всех постов блога"""
    posts = Post.objects.filter(published=True)
    
    # Поиск
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | 
            Q(content__icontains=search_query) |
            Q(tags__icontains=search_query)
        )
    
    # Фильтрация по категории
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    
    # Пагинация
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Получаем все категории для фильтра
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_slug,
    }
    return render(request, 'blog/blog_list.html', context)


def post_detail(request, slug):
    """Детальная страница поста"""
    post = get_object_or_404(Post, slug=slug, published=True)
    
    # Увеличиваем счетчик просмотров
    post.views_count += 1
    post.save(update_fields=['views_count'])
    
    # Получаем комментарии
    comments = Comment.objects.filter(post=post, approved=True)
    
    # Получаем похожие посты
    similar_posts = Post.objects.filter(
        published=True,
        category=post.category
    ).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'comments': comments,
        'similar_posts': similar_posts,
    }
    return render(request, 'blog/post_detail.html', context)


def about(request):
    """Страница "О себе" """
    # Получаем профиль
    try:
        profile = Profile.objects.get(user__username='kirill')
    except Profile.DoesNotExist:
        profile = None
    
    # Получаем навыки по категориям
    skills_by_category = {}
    for skill in Skill.objects.all():
        category = skill.get_category_display()
        if category not in skills_by_category:
            skills_by_category[category] = []
        skills_by_category[category].append(skill)
    
    context = {
        'profile': profile,
        'skills_by_category': skills_by_category,
    }
    return render(request, 'blog/about.html', context)


def contact(request):
    """Страница контактов"""
    return render(request, 'blog/contact.html')