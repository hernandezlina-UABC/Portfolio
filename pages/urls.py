from django.urls import path
# from .views import about_me_view, experience_view, contact_view # import the view function one by one
from pages import views # import all the view functions from vies.py

urlpatterns = [
    path('', views.about_me_view, name='about_me'),
    path('contact/', views.contact_view, name='contact'),
    path('experience/', views.experience_view, name='experience'),
]