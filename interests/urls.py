from django.urls import path
from . import views

urlpatterns = [
    path('send/<int:pk>/', views.send_interest, name='send_interest'),
    path('inbox/', views.inbox, name='inbox'),
    path('respond/<int:pk>/<str:action>/', views.respond, name='respond'),
]