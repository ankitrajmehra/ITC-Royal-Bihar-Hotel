# File: hotel/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('',                    views.home,              name='home'),
    path('about/',              views.about,             name='about'),
    path('rooms/',              views.rooms,             name='rooms'),
    path('dining/',             views.dining,            name='dining'),
    path('spa/',                views.spa,               name='spa'),
    path('gallery/',            views.gallery,           name='gallery'),
    path('locations/',          views.locations,         name='locations'),
    path('contact/',            views.contact,           name='contact'),
    path('book/',               views.book_room,         name='book_room'),
    path('location-enquiry/',   views.location_enquiry,  name='location_enquiry'),
    path('chatbot/',            views.chatbot,           name='chatbot'),
]
