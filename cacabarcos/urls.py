from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("game.urls")),  # todas as rotas do app game ficam disponíveis
]
