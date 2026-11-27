from django.urls import path
from . import views

app_name = 'produits'

urlpatterns = [
   # path('produits_liste/', views.ProduitsListView.as_view(), name='produits_liste'),
   path('produits_liste/', views.FProduitsListView.as_view(), name='produits_liste'),
    path('produits_details/<int:pk>/',views.ProduitsDetailView.as_view(), name='produits_details'),
    #path('produits_create/', views.ProduitsCreateView.as_view(), name='produits_create'),
    #path('produits_update/<int:pk>/', views.ProduitsUpdateView.as_view(), name='produits_update'),
    #path('produits_delete/<int:pk>/', views.ProduitsDeleteView.as_view(), name='produits_delete'),
    path('produits_delete/<int:pk>/', views.FProduitsDeleteView.as_view(), name='produits_delete'),
    path('produits_create/', views.FProduitsCreateView.as_view(), name='produits_create'),
     path('produits_update/<int:pk>/', views.FProduitsUpdateView.as_view(), name='produits_update'),
]
  


