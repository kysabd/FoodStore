from django.db import models

class Category(models.Model):
    name = models.CharField("Категория", max_length=50)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField("Название", max_length=100)
    price = models.IntegerField("Цена")
    # Используем URL, чтобы не настраивать хранилище картинок сейчас
    image_url = models.URLField("Ссылка на фото", blank=True)

    def __str__(self):
        return self.name