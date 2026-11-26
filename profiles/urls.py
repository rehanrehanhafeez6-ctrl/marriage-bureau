from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/create/', views.create_profile, name='create_profile'),
    path('profile/me/', views.my_profile, name='my_profile'),
    path('profiles/', views.profile_list, name='profile_list'),
    path('profiles/<int:pk>/', views.profile_detail, name='profile_detail'),
]