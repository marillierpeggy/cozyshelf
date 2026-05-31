from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    STATUS_CHOICES = [
        ("wishlist", "Envie"),
        ("tbr", "A lire"),
        ("reading", "En cours"),
        ("finished", "Terminé"),
        ("dnf", "Abandonné"),
    ]

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    cover_url = models.URLField(blank=True)
    description = models.TextField(blank=True)

    page_count = models.IntegerField(null=True, blank=True)

    current_page = models.IntegerField(default=0)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="tbr")

    rating = models.IntegerField(null=True, blank=True)  # 1 à 5 par exemple
    notes = models.TextField(blank=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def progress_percentage(self):
        if self.page_count and self.page_count > 0:
            return round((self.current_page / self.page_count) * 100)
        return 0

    def __str__(self):
        return self.title
