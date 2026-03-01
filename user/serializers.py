from rest_framework import serializers

from user.models import User
from wallet.models import Wallet
# Instead of writing what i want one by one i call my iser model and pass the fields that i want in a list
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'phone_number', 'password']

        # you can only write password but cant read it
        extra_kwargs = {'password': {'write_only': True}}

        def create(self, validated_data):
            user=User.objects.create_user(**validated_data)
            Wallet.objects.create(
                user=user,
                wallet_name=user.phone_number[1:]
            )
            return user