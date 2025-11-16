from django.shortcuts import render, get_object_or_404
from .models import Movie, Genre, Tag

def home(request):
    featured = Movie.objects.filter(status='published').prefetch_related('genres','tags').order_by('-created_date')[:3]
    stats = {
        'movies': Movie.objects.filter(status='published').count(),
        'genres': Genre.objects.count(),
        'tags': Tag.objects.count(),
    }
    return render(request, 'home.html', {'featured': featured, 'stats': stats})

def movies_list(request):
    movies = Movie.objects.filter(status='published').prefetch_related('genres','tags').order_by('-created_date')
    return render(request, 'pages/movies_list.html', {'movies': movies})

def movie_detail(request, slug):
    movie = get_object_or_404(
        Movie.objects.prefetch_related('genres','tags'),
        slug=slug, status='published'
    )
    related = Movie.objects.filter(
        status='published', genres__in=movie.genres.all()
    ).exclude(id=movie.id).distinct().prefetch_related('genres','tags')[:3]
    return render(request, 'pages/movie_detail.html', {'movie': movie, 'related': related})

def about(request):
    tags = Tag.objects.all().order_by('name')
    return render(request, 'pages/about.html', {'tags': tags})
