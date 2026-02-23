from django.contrib import admin

# Register your models here.
# admin.py
from django.contrib import admin
from .models import Agriculturist, Testimonial

class AgriculturistAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'experience', 'contact', 'date_joined')
    readonly_fields = ('date_joined',)

admin.site.register(Agriculturist, AgriculturistAdmin)
admin.site.register(Testimonial)




