from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    
    path('movies/', views.movies_list, name='movies_list'),
    path('movies/<int:pk>/', views.movies_details, name='movies_details'),
    path('movies/new/', views.movies_create, name='movies_create'),
    path('movies/<int:pk>/edit/', views.movies_update, name='movies_update'),
    path('movies/<int:pk>/delete', views.movies_delete, name='movies_delete'),
    

    path('directors/', views.directors_list, name='directors_list'),
    path('directors/<int:pk>/', views.directors_details, name='directors_details'),
    path('directors/new/', views.directors_create, name='directors_create'),
    path('directors/<int:pk>/edit/', views.directors_update, name='directors_update'),
    path('directors/<int:pk>/delete', views.directors_delete, name='directors_delete'),
    
    path('auth/signup', views.SignUpView.as_view(), name='signup'),
]