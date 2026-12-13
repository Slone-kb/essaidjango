from django.contrib import admin
from .models import Produits, ImageProduits

# Register your models here.


class ImageProduitsInline(admin.TabularInline):
    model = ImageProduits


@admin.register(Produits)  #admin.site.register(Produits, ProduitsAdmin)
class ProduitsAdmin(admin.ModelAdmin):
    inlines = [
        ImageProduitsInline
               ]
    list_display = ('nom', 'prix', 'description', 'active', 'live')
    search_fields = ('nom', 'description')
    list_filter = ('active', 'live', 'prix')
    list_editable = ('active', 'live', 'nom')
    list_display_links = ('prix',)




#pour la mise en page de l admin
admin.site.site_header="Formation Django"
admin.site.site_title="Formation Django"
admin.site.index_title="Formation Django"



