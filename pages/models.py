from django.db import models
from django.utils.text import slugify

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Genres'
    def __str__(self): return self.name
    def save(self, *a, **k):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*a, **k)

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['name']
    def __str__(self): return self.name
    def save(self, *a, **k):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*a, **k)

STATUS_CHOICES = [('draft','Draft'), ('published','Published')]

class Movie(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField()
    long_description = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    imdb_url = models.URLField(blank=True)
    trailer_url = models.URLField(blank=True)
    release_date = models.DateField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    genres = models.ManyToManyField(Genre, related_name='movies', blank=True)
    tags = models.ManyToManyField(Tag, related_name='movies', blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)

    class Meta:
        ordering = ['-created_date']
        indexes = [models.Index(fields=['created_date']), models.Index(fields=['status'])]
    def __str__(self): return self.title
    def save(self, *a, **k):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*a, **k)
