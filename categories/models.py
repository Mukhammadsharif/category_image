from django.db import models
from django.urls import reverse
import os


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название категории')
    description = models.TextField(blank=True, verbose_name='Описание')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'pk': self.pk})


def category_image_upload_path(instance, filename):
    return f'categories/{instance.category.id}/{filename}'


class CategoryImage(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='images', verbose_name='Категория')
    image = models.ImageField(upload_to=category_image_upload_path, verbose_name='Изображение')
    title = models.CharField(max_length=200, blank=True, verbose_name='Название изображения')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата загрузки')

    class Meta:
        verbose_name = 'Изображение категории'
        verbose_name_plural = 'Изображения категорий'
        ordering = ['-uploaded_at']

    def __str__(self):
        return f'{self.category.name} - {self.title or "Изображение"}'

    def delete(self, *args, **kwargs):
        # Удаляем файл изображения при удалении объекта
        if self.image:
            if os.path.isfile(self.image.path):
                os.remove(self.image.path)
        super().delete(*args, **kwargs)