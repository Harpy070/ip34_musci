from django.shortcuts import render, redirect
from .models import Genre
from .forms import GenreForm

def index(request):
    return render(request, 'index.html')

def genres(request):
    genres_data = Genre.objects.all()
    return render(request, 'genres.html', {'genres': genres_data})

def add_genre(request):
    if request.method == "POST":
        genre = GenreForm(request.POST)
        if genre.is_valid():
            genre.save()
        return redirect('/genres')
    
    else:
        genreform = GenreForm()
        return render(request, "add_genre.html", {'form': genreform})

def edit_genre(request, id_genre):
    g = Genre.object.get(id=id_genre)

    if request.method == "POST":
        genre = GenreForm(request.POST, instance=g)
        if genre.is_valid():
            genre.save()
        return redirect('/genres')
    else:
        genreform = GenreForm(instance=g)
        return render(request, "add_genre.html", {'form': genreform})
    
def delete_genre(request, id_genre):
    g = Genre.object.get(id=id_genre)

    if request.method == "POST":
        genre = GenreForm(request.POST, instance=g)
        if genre.is_valid():
            genre.save()
        return redirect('/genres')
    else:
        genreform = GenreForm(instance=g)
        return render(request, "delete_genre.html", {'form': genreform})