from django.contrib import admin
from django.urls import path
from filmes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('novo/', views.novo_filme, name='novo_filme'),
    path('editar/<int:pk>/', views.editar_filme, name='editar_filme'),
    path('excluir/<int:pk>/', views.excluir_filme, name='excluir_filme'),
    path('buscar_tmdb/', views.buscar_tmdb, name='buscar_tmdb'),
]
