from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (ListView, 
                                  DetailView, 
                                  CreateView, 
                                  UpdateView, 
                                  DeleteView
     )

from .forms import ProduitsForm

from .models  import Produits
from django.views import View


# Create your views here.

# class based views
class ProduitsListView(ListView):
    model = Produits #ou model=Produits.objects.all()
    template_name = "produits/produits_liste.html"
    context_object_name = "produits"
    ordering = ['nom']
   # paginate_by = 5

# fonction transformer en class based views
class FProduitsListView(View):
    template_name="produits/produits_liste.html"
    def get(self, request, *args, **kwargs):
        produits_list=Produits.objects.all()
        return render(request, self.template_name, {'produits': produits_list})


class FProduitsCreateView(View):
    template_name="produits/Produits_create.html"
    form=ProduitsForm()
    context = {'form':form}
    def get(self, request, *args, **kwargs):
             
        return render(request, self.template_name, self.context)
    
    def post(self, request, *args, **kwargs):
        form = ProduitsForm(request.POST)
        if form.is_valid():
            form.save()
        form = ProduitsForm()  # Réinitialiser le formulaire après l'enregistrement
        return redirect('produits:produits_liste')
        self.context = {'form': form}
        return render(request, self.template_name, self.context)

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


class Mixins:
    def get_object(self, pk=None):
        if pk is not None:
            return get_object_or_404(Produits, pk=pk)
        return None



class FProduitsDeleteView(View, Mixins):
    template_name="produits/produits_delete.html"
    
    
    def get(self, request, *args, **kwargs):
        obj=self.get_object(self.kwargs.get('pk'))
        return render(request, self.template_name, {'produits': obj})


    def post(self, request, *args, **kwargs):
        obj=self.get_object(self.kwargs.get('pk'))
        if obj is not None:
            obj.delete()
        return redirect('produits:produits_liste')

class FProduitsUpdateView(View, Mixins):
    template_name="produits/produits_update.html"
       
    def get(self, request, *args, **kwargs):
        produits=self.get_object(self.kwargs.get('pk'))
        form=ProduitsForm(instance=produits)
        return render(request, self.template_name, {'produits': produits, 'form': form})

    def post(self, request, *args, **kwargs):
        produits=self.get_object(self.kwargs.get('pk'))
        form=ProduitsForm(request.POST, instance=produits)
        if form.is_valid():
            form.save()
            return redirect('produits:produits_liste')
        return render(request, self.template_name, {'form': form,  'produits': produits})
