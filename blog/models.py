from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Profile(models.Model):
    """Профиль пользователя с дополнительной информацией"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True, verbose_name="О себе")
    location = models.CharField(max_length=100, blank=True, verbose_name="Местоположение")
    birth_date = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Аватар")
    github_url = models.URLField(blank=True, verbose_name="GitHub")
    linkedin_url = models.URLField(blank=True, verbose_name="LinkedIn")
    website_url = models.URLField(blank=True, verbose_name="Веб-сайт")
    
    def __str__(self):
        return f'{self.user.username} Profile'


class Category(models.Model):
    """Категории для постов блога"""
    name = models.CharField(max_length=100, verbose_name="Название")
    slug = models.SlugField(unique=True, verbose_name="URL")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    
    def __str__(self):
        return self.name


class Post(models.Model):
    """Посты блога"""
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    slug = models.SlugField(unique=True, verbose_name="URL")
    content = models.TextField(verbose_name="Содержание")
    excerpt = models.TextField(max_length=300, blank=True, verbose_name="Краткое описание")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категория")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    published = models.BooleanField(default=True, verbose_name="Опубликовано")
    featured_image = models.ImageField(upload_to='blog_images/', blank=True, null=True, verbose_name="Изображение")
    tags = models.CharField(max_length=200, blank=True, verbose_name="Теги (через запятую)")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Количество просмотров")
    
    class Meta:
        verbose_name = "Пост"
        verbose_name_plural = "Посты"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_tags_list(self):
        """Возвращает список тегов"""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []


class Comment(models.Model):
    """Комментарии к постам"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Пост")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    content = models.TextField(verbose_name="Содержание")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата создания")
    approved = models.BooleanField(default=True, verbose_name="Одобрено")
    
    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-created_at']
    
    def __str__(self):
        return f'Комментарий от {self.author.username} к "{self.post.title}"'


class Skill(models.Model):
    """Навыки программиста"""
    name = models.CharField(max_length=100, verbose_name="Название")
    level = models.IntegerField(choices=[(i, f'{i}%') for i in range(0, 101, 10)], default=50, verbose_name="Уровень")
    category = models.CharField(max_length=50, choices=[
        ('programming', 'Программирование'),
        ('framework', 'Фреймворки'),
        ('tools', 'Инструменты'),
        ('other', 'Другое')
    ], default='programming', verbose_name="Категория")
    
    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"
    
    def __str__(self):
        return f'{self.name} ({self.level}%)'