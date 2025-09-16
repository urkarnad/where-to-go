import random
from django.shortcuts import render, redirect


def index(request):
    places = request.session.get('places', [])
    random_place = None

    if "random_place" in request.GET and places:
        weighted_list = []
        for place in places:
            weighted_list.extend([place] * place["rating"])

        random_place = random.choice(weighted_list)
    return render(request, 'places/index.html', {'random_place': random_place})

def places_list(request):
    places = request.session.get("places", [])
    return render(request, 'places/places_list.html', {'places': places})

def add_place(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        location = request.POST.get('location')
        try:
            rating = int(request.POST.get('rating'))
        except(ValueError, TypeError):
            rating = 1

        if name and 1 <= rating <= 5:
            new_place = {
                'name': name,
                'description': description,
                'location': location,
                'rating': rating,
            }

            places = request.session.get('places', [])
            places.append(new_place)
            request.session['places'] = places

            return redirect('places:places_list')
    return render(request, "places/add_place.html")

def places_detail(request, pk):
    places = request.session.get('places', [])
    place = places[pk]
    return render(request, 'places/places_detail.html', {'place': place})
