#!/bin/bash
# KinoFond — Tezkor o'rnatish skripti
set -e
echo "🎬 KinoFond o'rnatilmoqda..."

python -m venv venv
source venv/bin/activate

echo "📦 Kutubxonalar o'rnatilmoqda..."
pip install -q -r requirements.txt

echo "🗄️  Ma'lumotlar bazasi tayyorlanmoqda..."
python manage.py makemigrations
python manage.py migrate

echo "🌱 Boshlang'ich ma'lumotlar yuklanmoqda..."
python manage.py seed_data

echo ""
echo "✅ O'rnatish tugadi!"
echo "────────────────────────────────"
echo "▶  python manage.py runserver"
echo "🌐 http://127.0.0.1:8000/"
echo "🛡  Admin: admin@kinofond.uz / admin123"
echo "────────────────────────────────"
