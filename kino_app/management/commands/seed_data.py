"""
python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from kino_app.models import Genre, Actor, Movie, MovieGenre, MovieCast, Rating, Favorite, News

User = get_user_model()


GENRES = [
    ("Drama", "drama"),
    ("Komediya", "komediya"),
    ("Melodrama", "melodrama"),
    ("Tarixiy", "tarixiy"),
    ("Jangovar", "jangovar"),
    ("Sarguzasht", "sarguzasht"),
    ("Animatsiya", "animatsiya"),
    ("Triller", "triller"),
]

ACTORS = [
    {"full_name": "Bahodir Yo'ldoshev", "bio": "O'zbek kino va teatrining yetakchi aktyori."},
    {"full_name": "Dildora Qosimova", "bio": "O'zbekistonning mashhur aktrisa va rejissori."},
    {"full_name": "Mirzo Ibrohimov", "bio": "Ko'plab milliy filmlarda bosh rollarni o'ynagan aktyor."},
    {"full_name": "Sabohat Rahimova", "bio": "O'zbek kino san'atining yorqin vakili."},
    {"full_name": "Jasur Toshmatov", "bio": "Yoshlarning sevimli aktyori."},
    {"full_name": "Nilufar Usmonova", "bio": "Ko'p qirrali o'zbek aktrisa."},
]

MOVIES = [
    {
        "title": "Mahalla",
        "description": "O'zbek mahallasidagi oddiy odamlarning hayoti haqida issiq, samimiy hikoya. Bu film do'stlik, muhabbat va insoniylik qadriyatlarini ulug'laydi.",
        "year": 2022, "duration": 110, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Drama", "Melodrama"],
        "cast": [("Bahodir Yo'ldoshev", "Bosh qahramon"), ("Dildora Qosimova", "Asosiy qiz rol")],
    },
    {
        "title": "Alpomish",
        "description": "Qadimgi o'zbek eposi asosida yaratilgan tarixiy-badiiy film. Alpomish qahramonligini va xalq ruhini aks ettiruvchi epik asar.",
        "year": 2023, "duration": 135, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Tarixiy", "Jangovar", "Sarguzasht"],
        "cast": [("Mirzo Ibrohimov", "Alpomish"), ("Sabohat Rahimova", "Barchinoy")],
    },
    {
        "title": "Do'stlar",
        "description": "Maktab do'stlarining yillar o'tgach qayta uchrashishi va hayot sinashlari haqida kulgili va ta'sirli komediya.",
        "year": 2023, "duration": 95, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Komediya"],
        "cast": [("Jasur Toshmatov", "Sarvar"), ("Bahodir Yo'ldoshev", "Nodir")],
    },
    {
        "title": "Ona",
        "description": "Ona muhabbati va farzandlik burchi haqida chuqur his-tuyg'uli, yurakni ezuvchi melodrama.",
        "year": 2021, "duration": 120, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Melodrama", "Drama"],
        "cast": [("Nilufar Usmonova", "Ona"), ("Dildora Qosimova", "Qiz")],
    },
    {
        "title": "Toshkent Tuni",
        "description": "Zamonaviy Toshkentda kechayotgan sarguzasht va sirli voqealar silsilasi. Shahar yashirishlar va ochishlar bilan to'la.",
        "year": 2023, "duration": 105, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Triller", "Sarguzasht"],
        "cast": [("Mirzo Ibrohimov", "Tergovchi"), ("Jasur Toshmatov", "Shubhali shaxs")],
    },
    {
        "title": "Baxt Yo'li",
        "description": "Ikki sevishganning murakkab, sinovli yo'li — yoshlik, orzular va katta muhabbat haqida samimiy film.",
        "year": 2022, "duration": 100, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Melodrama"],
        "cast": [("Jasur Toshmatov", "Botir"), ("Nilufar Usmonova", "Malika")],
    },
    {
        "title": "Samarqand Sirli",
        "description": "Buyuk Samarqandning tarixiy ko'chalari orqali sayohat — tarix va zamonaviylik tutashuvidagi sirlar.",
        "year": 2024, "duration": 118, "status": "upcoming",
        "video_url": "",
        "genres": ["Tarixiy", "Sarguzasht"],
        "cast": [("Bahodir Yo'ldoshev", "Tarixchi"), ("Sabohat Rahimova", "Yordamchi")],
    },
    {
        "title": "Qizil Olma",
        "description": "O'zbek animatsiyasi — bolalar uchun qiziqarli, rangbarang va tarbiyaviy multfilm.",
        "year": 2023, "duration": 75, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Animatsiya"],
        "cast": [],
    },
    {
        "title": "Tog' Cho'qqisi",
        "description": "Tog'da omon qolish uchun kurashayotgan ekspeditsiya a'zolari — jasorat va do'stlik haqida.",
        "year": 2022, "duration": 127, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Jangovar", "Sarguzasht"],
        "cast": [("Mirzo Ibrohimov", "Ekspeditsiya boshlig'i")],
    },
    {
        "title": "Yangi Yil Kechasi",
        "description": "Yangi yil kechasida yuz beradigan quvnoq, kutilmagan va romantik voqealar komediyasi.",
        "year": 2023, "duration": 88, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Komediya", "Melodrama"],
        "cast": [("Dildora Qosimova", "Zuhra"), ("Jasur Toshmatov", "Jamshid")],
    },
    {
        "title": "Temur Imperiyasi",
        "description": "Amir Temur davlati va uning buyuk tarixi haqidagi epik kinematografik asar. 2025-yilda premyera.",
        "year": 2025, "duration": 150, "status": "upcoming",
        "video_url": "",
        "genres": ["Tarixiy", "Jangovar"],
        "cast": [("Bahodir Yo'ldoshev", "Amir Temur")],
    },
    {
        "title": "Yoz Kechasi",
        "description": "Qishloq yozidagi romantik voqealar — tabiat, muhabbat va yoshlikning go'zalligi haqida.",
        "year": 2021, "duration": 93, "status": "active",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "genres": ["Drama", "Melodrama"],
        "cast": [("Nilufar Usmonova", "Mohira"), ("Mirzo Ibrohimov", "Kamol")],
    },
]

NEWS_DATA = [
    {
        "title": "O'zbekiston kinematografiyasi 2024-yil yakunlari: rekord ko'rsatkichlar",
        "content": """O'zbekiston Madaniyat vazirligi 2024-yilni kinematografiya sohasida rekord yil sifatida e'lon qildi. 
        
        Bu yil mamlakatda 47 ta yangi o'zbek filmi ishlab chiqarildi, bu o'tgan yilga nisbatan 30 foizga ko'p. Kinoteatrlar tomosha-binlari soni ham 15 foizga oshdi.
        
        Vazir ma'lumotlariga ko'ra, 2024-yilda o'zbek filmlari xalqaro festivallarda 12 ta mukofot qo'lga kiritdi. Ayniqsa, "Alpomish" filmi Osiyo kinofestivalida eng yaxshi rejissura mukofotini oldi.
        
        2025-yil uchun yana ulkan rejalar mavjud: 60 dan ortiq yangi loyiha moliyalashtirilishi rejalashtirilmoqda.""",
    },
    {
        "title": "Yangi kinopavil'on qurilishi: zamonaviy studiya majmuasi ochiladi",
        "content": """Toshkentda O'zbekiston kinostudiyasining yangi, zamonaviy pavilyoni qurilishi boshlanmoqda. 
        
        Loyiha 2026-yilga qadar tugallanishi kutilmoqda. Yangi majmua 5 ta katta kinopavilyondan, zamonaviy ovoz yozish studiyalaridan va maxsus effektlar bo'limidan iborat bo'ladi.
        
        Investitsiya hajmi 50 million dollar atrofida bo'lib, bu O'zbekiston kinosohasiga eng katta qo'yilmalardan biri hisoblanadi. Loyiha amalga oshirilgach, yiliga 100 dan ortiq film ishlab chiqarish imkoni yaratiladi.""",
    },
    {
        "title": "O'zbek filmlari endi xalqaro platformalarda",
        "content": """O'zbekiston Madaniyat vazirligi va bir qator xalqaro streaming platformalar o'rtasida hamkorlik bitimi imzolandi.
        
        Ushbu bitimga ko'ra, tanlangan o'zbek filmlari yaqin orada Netflix, Amazon Prime va boshqa yirik platformalarda namoyish etila boshlaydi. Avval subtitrlangan, keyinchalik dublyaj qilingan variantlari ham taqdim etiladi.
        
        Bu qadam o'zbek kinematografiyasini xalqaro maydonga olib chiqishda muhim qadam bo'ladi, deb ta'kidlaydi mutaxassislar.""",
    },
    {
        "title": "Yoshlar uchun kinomaktab dasturi e'lon qilindi",
        "content": """Madaniyat vazirligi yoshlar orasida kino san'atini rivojlantirish maqsadida maxsus dastur ishga tushirdi.
        
        Dastur doirasida 18-25 yoshli istedodli yoshlar bepul rejissura, operatorlik va aktyor mahorati kurslarida ta'lim oladilar. Har yili 50 ta o'rin ajratilib, eng yaxshi bitiruvchilar o'z qisqa metrajli filmlarini suratga olish imkoniyatiga ega bo'ladilar.
        
        Ariza qabul qilish 1-mart kuni boshlanadi. Tafsilotlar uchun vazirlik rasmiy saytiga murojaat qiling.""",
    },
    {
        "title": "\"Alpomish\" filmi Osiyoning 10 ta mamlakati kinoteatrlarida namoyish etiladi",
        "content": """O'zbek epik filmi \"Alpomish\" kelgusi oy Osiyo mintaqasining 10 ta mamlakatida keng tarqatilishi ma'lum qilindi.
        
        Janubiy Koreya, Yaponiya, Xitoy, Hindiston va boshqa mamlakatlarda namoyish etilajak film allaqachon katta qiziqish uyg'otmoqda. Film 6 ta tilda dublyaj qilindi.
        
        Rejissyor Aziz Raximov: \"Bu o'zbek xalqining madaniyati va tarixi butun dunyo bilan tanishishi uchun ajoyib imkoniyat\", dedi.""",
    },
]


class Command(BaseCommand):
    help = 'Boshlang\'ich ma\'lumotlarni bazaga yuklaydi'

    def handle(self, *args, **options):
        self.stdout.write("🎬 KinoFond seed data yuklanmoqda...\n")

        # Superuser
        if not User.objects.filter(email='admin@kinofond.uz').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@kinofond.uz',
                password='admin123',
                name='Admin',
                role='admin',
            )
            self.stdout.write(self.style.SUCCESS('✅ Admin yaratildi: admin@kinofond.uz / admin123'))

        # Test users
        for i in range(1, 4):
            email = f'user{i}@kinofond.uz'
            if not User.objects.filter(email=email).exists():
                User.objects.create_user(
                    username=f'user{i}',
                    email=email,
                    password='test1234',
                    name=f'Test Foydalanuvchi {i}',
                )
        self.stdout.write(self.style.SUCCESS('✅ Test userlar yaratildi'))

        # Genres
        genre_objs = {}
        for name, slug in GENRES:
            g, _ = Genre.objects.get_or_create(name=name, defaults={'slug': slug})
            genre_objs[name] = g
        self.stdout.write(self.style.SUCCESS(f'✅ {len(GENRES)} ta janr yaratildi'))

        # Actors
        actor_objs = {}
        for a in ACTORS:
            obj, _ = Actor.objects.get_or_create(full_name=a['full_name'], defaults={'bio': a['bio']})
            actor_objs[a['full_name']] = obj
        self.stdout.write(self.style.SUCCESS(f'✅ {len(ACTORS)} ta aktyor yaratildi'))

        # Movies
        for idx, m in enumerate(MOVIES):
            movie, created = Movie.objects.get_or_create(
                title=m['title'],
                defaults={
                    'description': m['description'],
                    'year': m['year'],
                    'duration': m['duration'],
                    'status': m['status'],
                    'video_url': m['video_url'],
                    'views': (idx + 1) * 127 + idx * 53,
                }
            )
            # Genres
            for gname in m['genres']:
                if gname in genre_objs:
                    MovieGenre.objects.get_or_create(movie=movie, genre=genre_objs[gname])
            # Cast
            for aname, role in m['cast']:
                if aname in actor_objs:
                    MovieCast.objects.get_or_create(
                        movie=movie, actor=actor_objs[aname],
                        defaults={'role_name': role}
                    )
        self.stdout.write(self.style.SUCCESS(f'✅ {len(MOVIES)} ta film yaratildi'))

        # Ratings
        active_movies = list(Movie.objects.filter(status='active'))
        users = list(User.objects.filter(is_superuser=False))
        import random
        random.seed(42)
        for movie in active_movies:
            for user in users:
                if random.random() > 0.3:
                    Rating.objects.get_or_create(
                        user=user, movie=movie,
                        defaults={'rating': random.randint(3, 5)}
                    )
            movie.update_rating()
        self.stdout.write(self.style.SUCCESS('✅ Reytinglar yaratildi'))

        # Favorites
        for user in users:
            for movie in random.sample(active_movies, min(3, len(active_movies))):
                Favorite.objects.get_or_create(user=user, movie=movie)
        self.stdout.write(self.style.SUCCESS('✅ Sevimlilar yaratildi'))

        # News
        for item in NEWS_DATA:
            News.objects.get_or_create(
                title=item['title'],
                defaults={'content': item['content'], 'is_published': True}
            )
        self.stdout.write(self.style.SUCCESS(f'✅ {len(NEWS_DATA)} ta yangilik yaratildi'))

        self.stdout.write(self.style.SUCCESS(
            '\n🎉 Barcha ma\'lumotlar muvaffaqiyatli yuklandi!\n'
            '────────────────────────────────────\n'
            '🌐 http://127.0.0.1:8000/\n'
            '🛡  http://127.0.0.1:8000/admin/\n'
            '   Email: admin@kinofond.uz\n'
            '   Parol: admin123\n'
            '────────────────────────────────────'
        ))
