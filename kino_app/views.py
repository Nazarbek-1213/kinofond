from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count
from django.views.decorators.http import require_POST

from .models import Movie, Genre, Actor, Rating, Favorite, View, News
from .forms import RegisterForm, LoginForm, RatingForm, SearchForm


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0]
    return request.META.get('REMOTE_ADDR')


# ─── HOME ──────────────────────────────────────────────────────────────────────
def home(request):
    trending = Movie.objects.filter(status='active').order_by('-views')[:8]
    latest = Movie.objects.filter(status='active').order_by('-created_at')[:8]
    upcoming = Movie.objects.filter(status='upcoming').order_by('-created_at')[:4]
    genres = Genre.objects.annotate(movie_count=Count('movies')).filter(movie_count__gt=0)
    search_form = SearchForm(request.GET or None)
    query = ''

    if search_form.is_valid():
        query = search_form.cleaned_data.get('q', '')
        if query:
            results = Movie.objects.filter(
                status='active', title__icontains=query
            ).order_by('-rating')
            return render(request, 'kino_app/search_results.html', {
                'results': results, 'query': query, 'search_form': search_form
            })

    return render(request, 'kino_app/home.html', {
        'trending': trending,
        'latest': latest,
        'upcoming': upcoming,
        'genres': genres,
        'search_form': search_form,
    })


# ─── MOVIE DETAIL ──────────────────────────────────────────────────────────────
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk, status='active')

    # Track view
    View.objects.create(
        user=request.user if request.user.is_authenticated else None,
        movie=movie,
        ip_address=get_client_ip(request)
    )
    movie.views += 1
    movie.save(update_fields=['views'])

    # User rating
    user_rating = None
    if request.user.is_authenticated:
        try:
            user_rating = Rating.objects.get(user=request.user, movie=movie)
        except Rating.DoesNotExist:
            pass

    # Is favorite
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, movie=movie).exists()

    # Related movies (same genre)
    genre_ids = movie.genres.values_list('id', flat=True)
    related = Movie.objects.filter(
        status='active', genres__in=genre_ids
    ).exclude(pk=movie.pk).distinct().order_by('-rating')[:6]

    rating_form = RatingForm(initial={'rating': user_rating.rating if user_rating else 0})

    return render(request, 'kino_app/movie_detail.html', {
        'movie': movie,
        'user_rating': user_rating,
        'is_favorite': is_favorite,
        'related': related,
        'rating_form': rating_form,
        'cast': movie.cast.select_related('actor').all(),
        'embed_url': movie.get_embed_url(),
        'star_range': range(1, 6),
    })


# ─── RATE MOVIE ────────────────────────────────────────────────────────────────
@login_required
@require_POST
def rate_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk, status='active')
    rating_value = int(request.POST.get('rating', 0))

    if 1 <= rating_value <= 5:
        obj, created = Rating.objects.update_or_create(
            user=request.user, movie=movie,
            defaults={'rating': rating_value}
        )
        movie.update_rating()
        messages.success(request, f"Bahoyingiz saqlandi: {rating_value}⭐")
    else:
        messages.error(request, "Noto'g'ri baho.")

    return redirect('movie_detail', pk=pk)


# ─── TOGGLE FAVORITE ───────────────────────────────────────────────────────────
@login_required
def toggle_favorite(request, pk):
    movie = get_object_or_404(Movie, pk=pk, status='active')
    fav, created = Favorite.objects.get_or_create(user=request.user, movie=movie)
    if not created:
        fav.delete()
        is_fav = False
        msg = "Sevimlilardan olib tashlandi"
    else:
        is_fav = True
        msg = "Sevimlilarga qo'shildi ❤️"

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'is_favorite': is_fav, 'message': msg})

    messages.success(request, msg)
    return redirect('movie_detail', pk=pk)


# ─── FAVORITES ─────────────────────────────────────────────────────────────────
@login_required
def favorites(request):
    favs = Favorite.objects.filter(user=request.user).select_related('movie').order_by('-created_at')
    return render(request, 'kino_app/favorites.html', {'favorites': favs})


# ─── GENRES ────────────────────────────────────────────────────────────────────
def genres_list(request):
    genres = Genre.objects.annotate(movie_count=Count('movies')).filter(movie_count__gt=0)
    return render(request, 'kino_app/genres.html', {'genres': genres})


def genre_movies(request, slug):
    genre = get_object_or_404(Genre, slug=slug)
    movies = Movie.objects.filter(status='active', genres=genre).order_by('-rating')
    return render(request, 'kino_app/genre_movies.html', {
        'genre': genre, 'movies': movies
    })


# ─── NEWS ──────────────────────────────────────────────────────────────────────
def news_list(request):
    news = News.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'kino_app/news.html', {'news': news})


def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk, is_published=True)
    recent = News.objects.filter(is_published=True).exclude(pk=pk)[:4]
    return render(request, 'kino_app/news_detail.html', {
        'news': news, 'recent': recent
    })


# ─── AUTH ──────────────────────────────────────────────────────────────────────
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.email = form.cleaned_data['email']
        user.name = form.cleaned_data.get('name', '')
        user.save()
        login(request, user)
        messages.success(request, "Xush kelibsiz! Muvaffaqiyatli ro'yxatdan o'tdingiz.")
        return redirect('home')
    return render(request, 'kino_app/auth/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        email = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, "Email yoki parol noto'g'ri.")
    form = LoginForm()
    return render(request, 'kino_app/auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')
