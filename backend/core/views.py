from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import IsAuthenticated

class CustomLoginView(ObtainAuthToken):
    """
    Takes username + password, validates them, 
    and returns a token along with basic user details.
    """
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'email': user.email
        }, status=status.HTTP_200_OK)

class CustomLogoutView(APIView):
    """
    Requires a valid token in the header. 
    Deletes the token from the database completely.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Delete the token from the DB so it can never be reused
        request.user.auth_token.delete()
        return Response({"message": "Successfully logged out."}, status=status.HTTP_200_OK)
