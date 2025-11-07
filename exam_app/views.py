from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')

def films_view(request):
    films = {
        'Joker': 7.5,
        'Inception': 8.8,
        'Titanic': 7.8,
        'Interstellar': 8.6,
        'Avengers: Endgame': 8.4,
        'Morbius': 5.2
    }
    return render(request, 'films.html', {'films': films})

