from django.contrib import admin
from .models import Genre, Tag, Movie

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name','slug','created_date','movie_count']
    search_fields = ['name','description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_date']
    def movie_count(self, obj): return obj.movies.filter(status='published').count()
    movie_count.short_description = 'Published Movies'

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name','slug','created_date','movie_count']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_date']
    def movie_count(self, obj): return obj.movies.filter(status='published').count()
    movie_count.short_description = 'Published Movies'

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title','status','rating','release_date','created_date']
    list_filter = ['status','release_date','genres']
    search_fields = ['title','description','long_description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['genres','tags']
    readonly_fields = ['created_date','updated_date']
    date_hierarchy = 'created_date'
    ordering = ['-created_date']
    fieldsets = (
        ('Basic Info', {'fields': ('title','slug','status','rating')}),
        ('Content', {'fields': ('description','long_description')}),
        ('Links', {'fields': ('imdb_url','trailer_url'), 'classes': ('collapse',)}),
        ('Relationships', {'fields': ('genres','tags')}),
        ('Dates', {'fields': ('release_date','created_date','updated_date'), 'classes': ('collapse',)}),
    )
