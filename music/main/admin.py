from django.contrib import admin
from .models import Genre

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'eng_title', 'description')
    search_fields = ('title', 'eng_title')
    list_editable = ('eng_title', 'description')