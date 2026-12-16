from django.contrib import admin
from .models import Tache

# Register your models here.


class TacheAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description', 'date_creation','fait')

admin.site.register(Tache, TacheAdmin)