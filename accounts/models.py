from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} профилі"
    

from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('торты', 'Торттар'),
        ('пирожные', 'Пирожноелар'),
        ('десерты', 'Десерттер'),
    ]

    name = models.CharField(max_length=200, verbose_name="Тауар атауы")
    category = models.CharField(
        max_length=50, 
        choices=[
            ('торты', 'Торттар'),
            ('пирожные', 'Пирожноелар'),
            ('десерты', 'Десерттер'),
        ],
        verbose_name="Категория"
    )
    price = models.IntegerField(verbose_name="Бағасы")
    image_url = models.URLField(max_length=500, verbose_name="Сурет сілтемесі (URL)")
    # Немесе суретті файл ретінде жүктегіңіз келсе: image = models.ImageField(upload_to='products/')

    def __clstr__(self):
        return self.name

    class Meta:
        verbose_name = "Тауар"
        verbose_name_plural = "Тауарлар"