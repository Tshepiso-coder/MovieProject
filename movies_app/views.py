from django.shortcuts import render, redirect, get_object_or_404
from .forms import MovieEntryForm
from .models import Movie
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods



# Create your views here.

def index(request):
    print(request.user.username, request.user.id, request.user.is_superuser)
    movies = [{"movie_name": "Rambo",
               "image_path":"images/rambo.jpg",
               "genre": "Action"},
               {"movie_name": "Fast and Furious",
                "image_path":"images/fast.jpg",
               "genre": "Thriller"},
               {"movie_name": "300",
                "image_path":"images/300.jpg",
               "genre": "Grit"},
               {"movie_name": "No Time to Die",
                "image_path":"images/jb007.jpg",
               "genre": "Thriller"}
               ]
      
    context = {"movies": movies}
    return render(request, "movies_app/index.html", context)

def movie_list(request): 
    movies = Movie.objects.all()
    context = {"movies": movies,
               "movie_pk": 62}   
    return render(request, "movies_app/movie_list.html", context)

def movie_add(request): 
    if request.method != 'POST':
        form = MovieEntryForm()
    else:
        form = MovieEntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False) 
            new_entry.review_by = request.user
            print(new_entry.review_by)
            new_entry.save()
            context={"movie":new_entry}
            response=render(request,"movies_app/partials/movie_row.html", context)
            response['HX-Trigger'] = 'success'
            return response

    context = {"form": form}
    return render(request, 'movies_app/partials/movie_entry.html', context)    

@require_http_methods('DELETE')
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk) 
    print(f"Movie to delete: {movie}")   
    movie.delete()
    response = HttpResponse(status=204)
    response['HX-Trigger'] = "movie-deleted"
    response['HX-Refresh'] = 'true'
    return response


def movie_update(request, pk):
    movie = get_object_or_404(Movie, pk=pk)   
    print(f"Movie to update: {movie.title} [{movie.pk}] user: {request.user.username}")
    if request.method =='POST':
        print("POST method used")
        form = MovieEntryForm(request.POST, instance=movie)
        if form.is_valid():
            movie = form.save()
            response = HttpResponse(status=204)
            response['HX-Trigger'] = 'success'
            response['HX-Refresh'] = 'true'
            return response
    context = {'form': MovieEntryForm(instance=movie),
               'movie': movie,
               'movie_pk': movie.pk}
    return render(request,"movies_app/partials/movie_update.html", context)


                                 
