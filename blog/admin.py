from django.contrib import admin
from .models import Profile, Category, Post, Comment, Skill


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'location', 'github_url']
    list_filter = ['location']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'bio']
    fieldsets = (
        ('Основная информация', {
            'fields': ('user', 'bio', 'location', 'birth_date', 'avatar')
        }),
        ('Социальные сети', {
            'fields': ('github_url', 'linkedin_url', 'website_url')
        }),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'description']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'created_at', 'published', 'views_count']
    list_filter = ['published', 'category', 'created_at', 'author']
    search_fields = ['title', 'content', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'excerpt', 'author', 'category', 'published')
        }),
        ('Содержание', {
            'fields': ('content', 'featured_image', 'tags')
        }),
        ('Статистика', {
            'fields': ('views_count',),
            'classes': ('collapse',)
        }),
    )
    filter_horizontal = []
    readonly_fields = ['views_count']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'author', 'created_at', 'approved']
    list_filter = ['approved', 'created_at', 'post']
    search_fields = ['content', 'author__username', 'post__title']
    date_hierarchy = 'created_at'
    actions = ['approve_comments', 'disapprove_comments']
    
    def approve_comments(self, request, queryset):
        queryset.update(approved=True)
        self.message_user(request, f'{queryset.count()} комментариев одобрено.')
    approve_comments.short_description = "Одобрить выбранные комментарии"
    
    def disapprove_comments(self, request, queryset):
        queryset.update(approved=False)
        self.message_user(request, f'{queryset.count()} комментариев отклонено.')
    disapprove_comments.short_description = "Отклонить выбранные комментарии"


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'category']
    list_filter = ['category', 'level']
    search_fields = ['name']
    list_editable = ['level']
    ordering = ['category', '-level']