from rest_framework import serializers
from letsgo.models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    date_joined = serializers.ReadOnlyField()

    class Meta:
        model = UserProfile
        fields = ['id',
                  'username',
                  'email',
                  'date_joined']
