from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from .models import CustomUser, Movie, Genre, Actor, MovieGenre, MovieCast, Rating, Favorite, View, News


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'name', 'role', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('email', 'username', 'name')
    ordering = ('-date_joined',)
    fieldsets = UserAdmin.fieldsets + (
        ('Qo\'shimcha', {'fields': ('name', 'role', 'avatar')}),
    )


class MovieGenreInline(admin.TabularInline):
    model = MovieGenre
    extra = 1


class MovieCastInline(admin.TabularInline):
    model = MovieCast
    extra = 1
    autocomplete_fields = ['actor']


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'status', 'rating', 'views', 'poster_preview', 'created_at')
    list_filter = ('status', 'year', 'genres')
    search_fields = ('title', 'description')
    list_editable = ('status',)
    readonly_fields = ('rating', 'views', 'created_at', 'poster_preview')
    inlines = [MovieGenreInline, MovieCastInline]
    fieldsets = (
        ('Asosiy ma\'lumot', {
            'fields': ('title', 'description', 'year', 'duration', 'status')
        }),
        ('Media', {
            'fields': ('poster', 'poster_preview', 'video_url')
        }),
        ('Statistika', {
            'fields': ('rating', 'views', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    def poster_preview(self, obj):
        if obj.poster:
            return format_html('<img src="{}" style="height:60px;border-radius:4px;">', obj.poster.url)
        return "—"
    poster_preview.short_description = 'Poster'


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'photo_preview')
    search_fields = ('full_name',)
    readonly_fields = ('photo_preview',)

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:60px;border-radius:50%;">', obj.photo.url)
        return "—"
    photo_preview.short_description = 'Rasm'


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'rating', 'created_at')
    list_filter = ('rating',)
    readonly_fields = ('created_at',)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(View)
class ViewAdmin(admin.ModelAdmin):
    list_display = ('movie', 'user', 'ip_address', 'watched_at')
    list_filter = ('movie',)
    readonly_fields = ('watched_at',)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    readonly_fields = ('created_at',)


# Admin panel sozlamalari
admin.site.site_header = "🎬 KinoFond Admin"
admin.site.site_title = "KinoFond"
admin.site.index_title = "Boshqaruv paneli"
