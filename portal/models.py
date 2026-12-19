from django.db import models
from django.conf import settings
# Create your models here.
class Thread(models.Model):
    title = models.CharField(max_length=50, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Опис", blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    created_by = models.ForeignKey()


class Forum(models.Model):
    title = models.CharField(max_length=50, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
