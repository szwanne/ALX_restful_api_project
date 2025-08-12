from django.urls import path
from . import views

urlpatterns = [
    path('letsgo/', views.UserProfileList.as_view())
]
