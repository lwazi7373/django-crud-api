# Import What we are serializing 
from .models import CustomUser
# Import authentication functionality 
from django.contrib.auth import authenticate
# Import the functionality to serialize 
from rest_framework import serializers

# ModelSerializer connects the serializer to a model and automatically builds fields and validators based on the model fields.
class RegisterSerializer (serializers.ModelSerializer):
    
    # Ensure password is write-only, i.e., it won't be returned in responses
    # write_only=True ensures the password is accepted on input but never returned in serialized responses.
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = CustomUser
        # Explicitly list fields we accept from the client
        fields = ['id', 'username', 'email', 'password'] # id ?

    # Validated_data is a Python dict, since DRF already converted and validated JSON into this.
    def create(self, validated_data):
        """
        Override create() to use create_user() instead of create()
        create_user() is the function that hashes the password 
        """
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'] 
        )
        return user  


# With the Serializer -> You are not linking to any model (CustomUser or otherwise).
   
class LoginSerializer(serializers.Serializer):
    # You are explicitly defining what kind of data the serializer expects from the client. 
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(username=username, password=password) # Checks if user with matching password exists

        if user is None:
            raise serializers.ValidationError("Invalid username or password")
        if not user.is_active:
            raise serializers.ValidationError("User account is disabled")
        
        data['user'] = user
        return data

# Serializer for returning user data (without password)    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'date_joined']
        read_only_fields = ['id', 'date_joined']    