from django.shortcuts import render, redirect
from .models import Cours
from .forms import CoursForm

# Create your views here.
def create_cours_views(request, *args, **kwargs):
    if request.method == "POST":
        form = CoursForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cours:liste_cours")
    else:
        form = CoursForm()
    return render(request, "cours/create_cours.html", {"form": form})

def liste_cours_views(request, *args, **kwargs):
    cours=Cours.objects.all()
    return render(request, "cours/liste_cours.html", {'cours': cours})



def details_cours_views(request, *args, **kwargs):
    cours=Cours.objects.get(pk=kwargs['pk'])
    return render(request, "cours/details_cours.html", {'cours': cours})

def update_cours_views(request, *args, **kwargs):
    cours=Cours.objects.get(pk=kwargs['pk'])
    if request.method == "POST":
        form = CoursForm(request.POST, instance=cours)
        if form.is_valid():
            form.save()
            return redirect("liste_cours")
    else:
        form = CoursForm(instance=cours)
    return render(request, "cours/update_cours.html", {"form": form})

def delete_cours_views(request, *args, **kwargs):
    message ="Etes vous sur de vouloir supprimer ce cours ?"
    cours=Cours.objects.get(pk=kwargs['pk'])
    if request.method == "POST":
        cours.delete()
        return redirect("liste_cours")
    return render(request, "cours/delete_cours.html", {'cours': cours, 'message': message})