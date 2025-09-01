from accounts.models import User
from rest_framework import serializers


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "email", "password", "date_joined"]
        extra_kwargs = {
            "password": {"write_only": True},
            "date_joined": {"read_only": True},
            "email": {"required": False}
        }

    def save(self, **kwargs):
        return User.objects.create_user(**self.validated_data)
