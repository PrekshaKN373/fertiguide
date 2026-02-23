from django.db import models

# Create your models here.
from django.db import models

# models.py
class Agriculturist(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(help_text="Years of experience")
    contact = models.CharField(max_length=15)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='agriculturists/', blank=True, null=True)  # <-- new field
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name




class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)  # e.g., Farmer, Agriculturist
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.role}"
    


class MandiPrice(models.Model):
    crop_name = models.CharField(max_length=200)
    market_name = models.CharField(max_length=200)
    min_price = models.CharField(max_length=50)
    max_price = models.CharField(max_length=50)
    modal_price = models.CharField(max_length=50)
    date = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.crop_name} - {self.market_name}"




