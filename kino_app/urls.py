from django.urls import path
from . import views

urlpatterns = [
    # Main
    path('', views.home, name='home'),

    # Movies
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:pk>/rate/', views.rate_movie, name='rate_movie'),
    path('movie/<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),

    # Genres
    path('genres/', views.genres_list, name='genres_list'),
    path('genres/<slug:slug>/', views.genre_movies, name='genre_movies'),

    # Favorites
    path('favorites/', views.favorites, name='favorites'),

    # News
    path('news/', views.news_list, name='news_list'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),

    # Auth
    path('auth/register/', views.register_view, name='register'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
]
