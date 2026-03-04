from rest_framework import viewsets, mixins
from .models import Category, SubCategory
from .serializers import CategorySerializer, SubCategorySerializer, CategoryDeteilSerializer
from rest_framework import viewsets
from .models import Film, Review
from .serializers import FilmSerializer, ReviewSerializer
from rest_framework import viewsets
from .models import Category, Genre, Movie, Review, News
from rest_framework import viewsets
from .models import Film, Review
from .serializers import FilmSerializer, ReviewSerializer
from .serializers import (
    CategorySerializer,
    GenreSerializer,
    MovieSerializer,
    ReviewSerializer,
    NewsSerializer
)



class CategoryViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer  
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CategoryDeteilSerializer
        return CategorySerializer

class SubCategoryViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer    

    from rest_framework import viewsets
from .models import Film, Review
from .serializers import FilmSerializer, ReviewSerializer

class FilmViewSet(viewsets.ModelViewSet):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'genres', GenreViewSet)
router.register(r'movies', MovieViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'news', NewsViewSet)

urlpatterns = [
    path('', include(router.urls)),
]