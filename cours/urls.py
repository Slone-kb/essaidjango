from django.urls import path
from . import views

app_name='cours'

urlpatterns=[
    path('create_cours/', views.create_cours_views, name='create_cours'),
    path('liste_cours/', views.liste_cours_views, name='liste_cours'),
    path('details_cours/<int:pk>/', views.details_cours_views, name='details_cours'),
    path('update_cours/<int:pk>/', views.update_cours_views, name='update_cours'),
    path('delete_cours/<int:pk>/', views.delete_cours_views, name='delete_cours'),
]