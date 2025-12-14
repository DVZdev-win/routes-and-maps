from django.urls import path
from . import views

urlpatterns = [
    path('', views.map_view, name='home'), 
    path('get-route/', views.get_route, name='get-route'),
]