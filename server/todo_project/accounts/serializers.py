from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, data):
        user = User.objects.create_user(username=data['username'], email=data['email'], password=data['password'])
        refresh = RefreshToken.for_user(user)
        return { "user": user, "refresh": str(refresh), "access": str(refresh.access_token)}
        
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']