from django.urls import path
from . import views  # Точка означает "из этой же папки"

urlpatterns = [
    # Когда пользователь введет /movies/, вызовется функция movie_list из views.py
    path('movies/', views.movie_list, name='movie_list'),
]
