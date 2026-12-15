from django.urls import path
from projects import views #import all the view functions from views

urlpatterns = [
    path('projects/', views.projects_view, name= 'projects')
]
