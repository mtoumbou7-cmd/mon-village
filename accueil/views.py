from django.shortcuts import render


def accueil(request):
    context = {'nom_village': 'Fanaye'}
    return render(request, 'accueil/index.html', context)


def a_propos(request):
    return render(request, 'accueil/a_propos.html', {'nom_village': 'Fanaye'})


def galerie(request):
    return render(request, 'accueil/galerie.html', {'nom_village': 'Fanaye'})


def contact(request):
    return render(request, 'accueil/contact.html', {'nom_village': 'Fanaye'})