from django.urls import path
from .views import  *

# starting = 'api/users/'

urlpatterns = [
    path('register/',RegisterApiView.as_view()),
    path('profile/<int:pk>/',UserProfileView.as_view()),
]