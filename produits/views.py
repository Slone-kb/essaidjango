from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (ListView, 
                                  DetailView, 
                                  CreateView, 
                                  UpdateView, 
                                  DeleteView
     )

from .forms import ProduitsForm

from .models  import Produits


# Create your views here.

# class based views
class ProduitsListView(ListView):
    model = Produits #ou model=Produits.objects.all()
    template_name = "produits/produits_liste.html"
    context_object_name = "produits"
    ordering = ['nom']
   # paginate_by = 5


class ProduitsDetailView(DetailView):
    queryset= Produits.objects.all()
    template_name ='produits/produits_details.html'


class ProduitsCreateView(CreateView):
  queryset = Produits.objects.all()
  template_name = "produits/produits_create.html"
  form_class = ProduitsForm
  success_url = reverse_lazy('produits_liste')


class ProduitsUpdateView(UpdateView):
     model = Produits
     template_name = "produits/produits_update.html"
     form_class = ProduitsForm
     success_url = reverse_lazy('produits:produits_liste')


class ProduitsDeleteView(DeleteView):
    queryset= Produits.objects.all()
    template_name= 'produits/produits_delete.html'
    success_url = reverse_lazy('produits:produits_liste')
   

     