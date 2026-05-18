from django.contrib.auth.models import User

from rest_framework.decorators import (
    api_view,
    permission_classes
)

from rest_framework.permissions import AllowAny

from rest_framework.response import Response


@api_view(['POST'])

@permission_classes([AllowAny])

def register(request):

    username = request.data['username']

    password = request.data['password']

    User.objects.create_user(
        username=username,
        password=password
    )

    return Response({
        "message": "User created successfully"
    })