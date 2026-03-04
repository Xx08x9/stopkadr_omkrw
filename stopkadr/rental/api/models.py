from django.db import models
from django.db import models
from django.db import models
from django.contrib.auth.models import User



class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='sub_categories')
    name = models.CharField(verbose_name='SubCategory', max_length=255)
    fuel_info = models.CharField(verbose_name='Fuel_info', max_length=255)
    info = models.CharField(verbose_name='Info', max_length=1000)
    icon = models.ImageField(upload_to='subcategory_icons/', null=True, blank=True)

    def __str__(self):
        return self.name

class Products(models.Model):
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='products', null=True) 
    model = models.CharField(verbose_name='Model', max_length=255)
    price = models.CharField(verbose_name='Price', max_length=255)
    fuel = models.CharField(verbose_name='Fuel', max_length=255)
    gearbox = models.CharField(verbose_name='Gearbox', max_length=255)
    car_body = models.CharField(verbose_name='Car Body', max_length=255)
    drive = models.CharField(verbose_name='Drive', max_length=255)
    volume = models.CharField(verbose_name='Volume', max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.model

    
class Film(models.Model):
    title = models.CharField(max_length=100)
    release_date = models.DateField()
    director = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)

    def __str__(self):
        return self.title

class Review(models.Model):
    film = models.ForeignKey(Film, related_name='reviews', on_delete=models.CASCADE)
    user = models.CharField(max_length=100)
    content = models.TextField()
    rating = models.IntegerField()

    def __str__(self):
        return f"{self.user} - {self.film.title}"

class Category(models.Model):
    name = models.CharField(verbose_name='Category', max_length=255)

    def __str__(self):
        return self.name    

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название жанра")

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    release_year = models.IntegerField(verbose_name="Год выпуска")
    country = models.CharField(max_length=100, verbose_name="Страна")
    duration = models.IntegerField(verbose_name="Длительность (мин)")
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="movies")
    genres = models.ManyToManyField(Genre, related_name="movies")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(verbose_name="Текст отзыва")
    rating = models.IntegerField(verbose_name="Оценка (1-10)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class News(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title