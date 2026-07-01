from django.shortcuts import render
from .models import Note  # Імпортуємо модель нотаток

# Create your views here.

def home_page(request):
    # 1. Забираємо ВСІ нотатки з бази даних
    # select_related('category') оптимізує запит, щоб Django одразу завантажив і назви категорій
    all_notes = Note.objects.all().select_related('category')
    
    # 2. Формуємо контекст — словник, дані з якого будуть доступні в HTML-файлі
    context = {
        'notes': all_notes,
        'title': 'Мої Нотатки'
    }
    
    # 3. Передаємо контекст у шаблон
    return render(request, 'notes/home.html', context)

