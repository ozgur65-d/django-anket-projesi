import datetime
from django.db import models
from django.utils import timezone
from django.contrib import admin # Admin süslemeleri için gerekli

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.question_text

    @admin.display(
        boolean=True,                # Yazı yerine ikon (tık/çarpı) gösterir
        ordering="pub_date",         # Bu sütuna göre sıralama yapma izni verir
        description="Yeni mi?",       # Tablo başlığında ne yazacağı
    )
    def was_published_recently(self):
        now = timezone.now()
        # Soru gelecekte değilse VE son 24 saat içindeyse True döner
        return now - datetime.timedelta(days=1) <= self.pub_date <= now

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text