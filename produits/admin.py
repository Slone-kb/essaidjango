from django.contrib import admin

from .models import Produits

# Register your models here.
@admin.register(Produits)  #admin.site.register(Produits, ProduitsAdmin)

class ProduitsAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'description', 'active', 'live')
    search_fields = ('nom', 'description')
    list_filter = ('active', 'live', 'prix')
    list_editable = ('active', 'live', 'nom')
    list_display_links = ('prix',)

admin.site.site_header="Formation Django"
admin.site.site_title="Formation Django"
admin.site.index_title="Formation Django"



