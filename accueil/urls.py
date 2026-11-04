from django.urls import path
from . import views

app_name = 'accueil'
urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('accueil/', views.accueil, name='accueil_page'),
    path('a-propos/', views.a_propos, name='a_propos'),
    path('galerie/', views.galerie, name='galerie'),
    path('contact/', views.contact, name='contact'),
]
