# APIView: Base class for creating API endpoints. You define HTTP methods (get, post, put, delete) as methods
from rest_framework.views import APIView
# Response object 
from rest_framework.response import Response
# Status Object 
from rest_framework import status
# Import Token to refresh access token after expiry
from rest_framework_simplejwt.tokens import RefreshToken
# Import your serializers
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer


class RegisterView(APIView):
    """
    POST /api/accounts/register/
    Create a new user account and return JWT tokens.
    No authentication required (anyone can register).
    """
    
    def post(self, request):
        """
        Request body expected:
        {
            "username": "john_doe",
            "email": "john@example.com",
            "password": "securepass123"
        }
        """
        # Pass incoming JSON data to serializer note we named it data, for consistancy do the same on the serializer
        serializer = RegisterSerializer(data=request.data)  
        # Validate the data (runs validate() methods)
        if serializer.is_valid():
            # Create the user (calls serializer.create())
            user = serializer.save()
            # Generate JWT tokens for the new user
            refresh = RefreshToken.for_user(user)
            # Return user data + tokens
            return Response({
                'user': UserSerializer(user).data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_201_CREATED)
        
        # If validation failed, return errors
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """
    POST /api/accounts/login/
    Authenticate user and return JWT tokens.
    No authentication required (anyone can attempt login).
    """
    
    def post(self, request):
        """
        Request body expected:
        {
            "username": "john_doe",
            "password": "securepass123"
        }
        """
        # Pass credentials to serializer
        serializer = LoginSerializer(data=request.data)
        
        # Validate credentials (runs validate() method which calls authenticate())
        if serializer.is_valid():
            # Get the authenticated user from validated_data
            user = serializer.validated_data['user']
            
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            
            # Return user data + tokens
            return Response({
                'user': UserSerializer(user).data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_200_OK)
        
        # If validation failed, return errors
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
