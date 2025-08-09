from django.shortcuts import redirect, render, get_object_or_404
from . models import Movie, Review
from django.contrib.auth.decorators import login_required
...
movies = [
    {'id': 1, 'name': 'Apocalypto', 'price': 10,
     'description': 'A young man is taken on a perilous '
     'journey to a world ruled by fear and oppression.'
     },
     {'id': 2, 'name': 'The Matrix', 'price': 11,
     'description': 'The Matrix is a computer-generated '
     'world designed to keep humans pacified while their '
     'bodies are used as a power source by the machines.'
     },
     {'id': 3, 'name': 'Bridge of Love', 'price': 12,
     'description': 'The story follows the lives of two brothers, Gael and '
     'Carlos, bound by their promise to support each other, but separated by an unfortunate accident.'
     },
     {'id': 4, 'name': 'Inception', 'price': 13,
     'description': 'A mind-bending heist thriller.'
     },
     {'id': 5, 'name': 'Titanic', 'price': 14,
     'description': 'A love story set against the '
     'backdrop of the sinking Titanic.'
     },
     {'id': 6, 'name': 'Three Fugitive', 'price': 15,
     'description': 'Three Fugitives is the story of a man named '
     'Lucas (Nick Nolte).He is a career criminal and a badass who'
     'has spent most of his life in jail.'
     },
     {'id': 7, 'name': 'Salaar', 'price': 16,
     'description': 'The film explores themes of loyalty, betrayal, and power struggles within Khansaar, '
     'hinting at a larger conspiracy involving a forgotten tribe and a bloody past.'
     },
     {'id': 8, 'name': 'Chucky Doll', 'price': 17,
     'description': 'Chucky is initially portrayed as a vicious serial killer who bleeds'
     'out from a gunshot wound and becomes Chucky through a soul transfer into a "Good Guy" doll.'
     },
     {'id': 9, 'name': 'Subservience', 'price': 18,
     'description': " Movie explores themes of domesticity, AI, and the potential "
     "dangers of unchecked technological advancement."
     },
     {'id': 10, 'name': 'Billions', 'price': 19,
     'description': "Billions delves into themes of wealth inequality, the abuse of power, ethical boundaries, "
     "and the lengths individuals will go to in pursuit of success and influence."
     },
     {'id': 11, 'name': 'Invasive', 'price': 20,
     'description': "A young woman secretly residing in a billionaire's lavish mansion stumbles"
     " upon dark secrets, sparking a desperate fight for survival."
     },
     {'id': 12, 'name': "Don't Move", 'price': 21,
     'description': "The movie delves into Iris's journey from grief and despair to finding the will to survive, "
     "and also explores 'the dark side of human nature through Richard's character."
     },
]   
...
def index(request):
    search_term = request.GET.get('search')
    if search_term:
        movies = Movie.objects.filter(name_icontains=search_term)
    else:
        movies = Movie.objects.all()
    template_data = {}
    template_data['title'] = 'Movies'
    template_data['movies'] = movies
    return render(request, 'movies/index.html',
                  {'template_data': template_data})
...
def show(request, id):
    movie = Movie.objects.get(id=id)
    reviews = Review.objects.filter(movie=movie)
    template_data = {}
    template_data['title'] = movie.name
    template_data['movie'] = movie
    template_data['reviews'] = reviews
    return render(request, 'movies/show.html',
                  {'template_data': template_data})
...
@login_required
def create_review(request, id):
    if request.method == 'POST' and request.POST['comment'] != '':
        movie = Movie.objects.get(id=id)
        review = Review()
        review.comment = request.POST['comment']
        review.movie = movie
        review.user = request.user
        review.save()
        return redirect('movies.show', id=id)
    else:
        return redirect('movies.show', id=id)

@login_required
def edit_review(request, id, review_id):
    review = get_object_or_404(Review, id=review_id)
    if request.user != review.user:
        return redirect('movies.show', id=id)

    if request.method == 'GET':
        template_data = {}
        template_data['title'] = 'Edit Review'
        template_data['review'] = review
        return render(request, 'movies/edit_review.html', {'template_data': template_data})
    elif request.method == 'POST' and request.POST['comment'] != '':
        review = Review.objects.get(id=review_id)
        review.comment = request.POST['comment']
        review.save()
        return redirect('movies.show', id=id)
    else:
        return redirect('movies.show', id=id)

@login_required
def delete_review(request, id, review_id):
    review = get_object_or_404(Review, id=review_id, user=request.user)
    review.delete()
    return redirect('movies.show', id=id)