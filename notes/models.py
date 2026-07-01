from django.db import models

# Create your models here.

class Category(models.Model):
    # Колонка title для назви категорії (наприклад, "Робота", "Особисте")
    title = models.CharField(max_length=100, verbose_name="Назва категорії")

    def str(self):
        return self.title


class Note(models.Model):
    # Колонка title для заголовка нотатки
    title = models.CharField(max_length=200, verbose_name="Заголовок нотатки")
    
    # Колонка text для великого тексту нотатки
    text = models.TextField(verbose_name="Текст нотатки")
    
    # Колонка reminder для дати та часу нагадування
    reminder = models.DateTimeField(verbose_name="Час нагадування")
    
    # Крок 2: Поєднуємо нотатку з категорією за допомогою зовнішнього ключа
    # on_delete=models.CASCADE означає: якщо видалити категорію, видаляться й всі її нотатки
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='notes', verbose_name="Категорія")

    def __str__(self):
        return self.title