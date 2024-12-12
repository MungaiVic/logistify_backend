from django.contrib.auth import authenticate, logout
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny

from authapp.models import CustomUser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import LoginSerializer, LogoutSerializer



@api_view(["GET","POST"])
@permission_classes(IsAuthenticated)
def verify_token(request):
    return Response(status=status.HTTP_200_OK, data={"message": "Authenticated"})


class UserLogin(APIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny, ]

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        user_found = authenticate(username=username, password=password)

        if user_found is not None:
            token, _ = Token.objects.get_or_create(user=user_found)
            # Get organisation
            user_data = {
                'auth_token': token.key,
                'user_id': str(user_found.id),
                'user_first_name': user_found.first_name,
                'user_last_name': user_found.last_name,
                'user_email': user_found.email,
                'role': user_found.role
            }

            if user_found.organization:
                user_data['org_id']= user_found.organization.id
            return Response(data=user_data, status=status.HTTP_200_OK)
        return Response(data={"message": "Unable to login with the provided credentials"},
                        status=status.HTTP_401_UNAUTHORIZED)

class UserLogout(APIView):
    serializer_class = LogoutSerializer
    permission_classes = [IsAuthenticated,]
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_id = request.data["user_id"]

        user_found = CustomUser.objects.get(id=user_id)

        if user_found is not None:
            token, _ = Token.objects.get_or_create(user=user_found)
            if token:
                token.delete()
                return Response(
                    data={
                        "message": "Logout successful"
                    }, status=status.HTTP_200_OK
                )
        return Response(
            data= {"message": "User not found"},
            status=status.HTTP_404_NOT_FOUND
        )
