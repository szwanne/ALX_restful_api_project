from django.shortcuts import render
from rest_framework import generics
from .serializers import UserProfileSerializer
from letsgo.models import UserProfile

# Create your views here.


class UserProfileList(generics.ListAPIView):
    serializer_class = UserProfileSerializer
    queryset = UserProfile.objects.all()

    # def get_query(self):
    #     return UserProfile.objects.filter(is_active=True)
