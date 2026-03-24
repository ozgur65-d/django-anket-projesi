from django.contrib import admin
from .models import Choice, Question

# Seçenekleri sorunun içinde satır olarak gösterir
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # İlk başta 3 boş seçenek kutusu açar

class QuestionAdmin(admin.ModelAdmin):
    # Alanları gruplandırma
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Tarih Bilgisi", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]
    
    # Ana listede görünecek sütunlar
    list_display = ["question_text", "pub_date", "was_published_recently"]
    
    # Sağ tarafa tarih filtresi ekler
    list_filter = ["pub_date"]
    
    # Arama çubuğu ekler
    search_fields = ["question_text"]

# Modeli yeni ayarlarınla kaydet
admin.site.register(Question, QuestionAdmin)
