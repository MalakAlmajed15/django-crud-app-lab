from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Movie, Director
from .forms import MovieForm, DirectorForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView

def homepage(request):
    return render(request, 'homepage.html')

def movies_list(request):
    movies = Movie.objects.all()
    return render(request, 'movies/movies-list.html', {'movies': movies})

def movies_details(request, pk):
    movie = Movie.objects.get(pk=pk)
    return render(request, 'movies/movies-details.html', {'movie': movie})

@login_required
def movies_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save()
            return redirect('movies_list')
        else :
            return render(request, 'movies/movies-form.html', {'form': form})
    else :
        form = MovieForm()
        return render(request, 'movies/movies-form.html', {'form': form})

@login_required
def movies_update(request, pk):
    movie = Movie.objects.get(pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            movie = form.save()
            return redirect('movies_list')
        else :
            return render(request, 'movies/movies-form.html', {'form': form})
    else :
        form = MovieForm(instance=movie)
        return render(request, 'movies/movies-form.html', {'form': form})

@login_required
def movies_delete(request, pk):
    movie = Movie.objects.get(pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movies_list')
    return render(request, 'movies/movies-delete.html', {'movie': movie})

def directors_list(request):
    directors = Director.objects.all()
    return render(request, 'directors/directors-list.html', {'directors': directors})

def directors_details(request, pk):
    director = Director.objects.get(pk=pk)
    return render(request, 'directors/directors-details.html', {'director': director})

@login_required
def directors_create(request):
    if request.method == 'POST':
        form = DirectorForm(request.POST)
        if form.is_valid():
            director = form.save()
            return redirect('directors_list')
        else :
            return render(request, 'directors/directors-form.html', {'form': form})
    else :
        form = DirectorForm()
        return render(request, 'directors/directors-form.html', {'form': form})

@login_required
def directors_update(request, pk):
    director = Director.objects.get(pk=pk)
    if request.method == 'POST':
        form = DirectorForm(request.POST, instance=director)
        if form.is_valid():
            director = form.save()
            return redirect('directors_list')
        else :
            return render(request, 'directors/directors-form.html', {'form': form})
    else :
        form = DirectorForm(instance=director)
        return render(request, 'directors/directors-form.html', {'form': form})

@login_required
def directors_delete(request, pk):
    director = Director.objects.get(pk=pk)
    if request.method == 'POST':
        director.delete()
        return redirect('directors_list')
    return render(request, 'directors/directors-delete.html', {'director': director})

class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/sign-up.html'
