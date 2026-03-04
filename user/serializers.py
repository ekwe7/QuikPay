# from rest_framework import serializers
# from rest_framework_simplejwt.tokens import RefreshToken
# from user.models import User
# from wallet.models import Wallet
# # Instead of writing what i want one by one i call my iser model and pass the fields that i want in a list
# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['first_name', 'last_name', 'username', 'email', 'phone_number', 'password']
#
#         # you can only write password but cant read it
#         extra_kwargs = {'password': {'write_only': True}}
#
#         # def create(self, validated_data):
#         #     user=User.objects.create_user(**validated_data)
#         #     Wallet.objects.create(
#         #         user=user,
#         #         wallet_name=user.phone_number[1:]
#         #     )
#         #     return user
#
# class LoginSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     password = serializers.CharField(max_length=100)
#
#         # this validates the email
#         def validate(self, data):
#             email = data.get('email')
#             password = data.get('password')
#
#             try:
#                 user = User.objects.get(email=email)
#             except User.DoesNotExist:
#                 raise serializers.ValidationError('Invalid credentials')
#             if not user.check_password(password):
#                 raise serializers.ValidationError('Invalid credentials')
#             if not user.is_active:
#                 raise serializers.ValidationError('Account is not active')
#
#             refresh = RefreshToken.for_user(user)
#             data = {
#                 "user": user.id,
#                 "access_token": str(refresh.access_token),
#                 "refresh": str(refresh),
#             }
#             return data


from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from user.models import User
from wallet.models import Wallet


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'phone_number', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    # ✅ create() is inside UserSerializer, not Meta
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Wallet.objects.create(
            user=user,
            wallet_name=user.phone_number[1:]
        )
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=100)

    # ✅ validate() is inside LoginSerializer, not over-indented
    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError('Invalid credentials')

        if not user.check_password(password):
            raise serializers.ValidationError('Invalid credentials')

        if not user.is_active:
            raise serializers.ValidationError('Account is not active')

        refresh = RefreshToken.for_user(user)
        return {
            "user": user.id,
            "access_token": str(refresh.access_token),
            "refresh": str(refresh),
        }