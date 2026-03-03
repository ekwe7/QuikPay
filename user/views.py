from django.shortcuts import render

from services.onboarding_service import create_user_and_wallet
from .serializers import UserSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
@api_view(['POST'])
def register(request):
    serializer = UserSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    create_user_and_wallet(serializer.validated_data)
    # after validation
    # (serializer.validated_data)
    # serializer.save()
    return Response({"message": "Registration successful"}, status=status.HTTP_201_CREATED)