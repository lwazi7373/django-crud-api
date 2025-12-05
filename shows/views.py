# Import functionality to allow access to only authenticated users
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Show, Favorite
from .serializers import ShowSerializer,FavoriteSerializer

class HomeView(APIView):
    """
    GET /api/shows/home/
    Returns all shows in the database.
    No authentication required (public endpoint).
    """
    def get(self, request):
        # Get all shows from database
        shows = Show.objects.all()  # QuerySet of Show objects
        
        # Convert QuerySet to JSON using serializer
        # Many=True because we're serializing multiple objects
        serializer = ShowSerializer(shows, many=True)
        
        # Return JSON response
        return Response(serializer.data, status=status.HTTP_200_OK)

class MoviesView(APIView):
    """
    GET /api/shows/movies/
    Returns all shows where showType = 'Movie'.
    """
    
    def get(self, request):
        # Filter for only movies
        movies = Show.objects.filter(showType='Movie')
        
        # Serialize the data
        serializer = ShowSerializer(movies, many=True)
        
        # Return JSON response
        return Response(serializer.data, status=status.HTTP_200_OK)

class TvShowsView(APIView):
    """
    GET /api/shows/movies/
    Returns all shows where showType = 'Movie'.
    """
    
    def get(self, request):
        # Filter for only movies
        tvshows = Show.objects.filter(showType='TvShow')
        
        # Serialize the data
        serializer = ShowSerializer(tvshows, many=True)
        
        # Return JSON response
        return Response(serializer.data, status=status.HTTP_200_OK)

class SelectedShowView(APIView): # Might need to check if the show is a favorite
    """
    GET /api/selectedShow/<id>/
    Returns a show the user has selected, from either the home, movies, tvshows, favorites page
    Not sure if Authentication is required(Since you can select a show from the favorites page)
    """
    def get(self, request, id): 
        # Get the desired show using the show's id  
        shows = Show.objects.get(showId=id)
        serializer = ShowSerializer(shows)

        # Return JSON response
        return Response(serializer.data, status=status.HTTP_200_OK)

class FavoriteView(APIView):
    """
    GET /api/favorites/<id>/
    Returns all favorite shows for a specific user.
    Authentication required.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, id): # id here is the user's Id
        # Make sure the authenticated user is requesting their own favorites
        if request.user.id != id: # If the id in the provided JWT(Since we need a8uthentication) is not equal to the id in the url
            return Response({'detail': 'Not authorized.'}, status=status.HTTP_403_FORBIDDEN)

        # Filter favorites by the user's ID
        # Remember the Favorite table only has the id's of the user's and show's.
        favorites = Favorite.objects.filter(user_id=id) # because of django's naming convertions (FK's are appended with _id)

        # Serialize and return
        serializer = FavoriteSerializer(favorites, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request, id) : # id here is the user's Id

        # Make sure the authenticated user is posting to their own favorites
        if request.user.id != id: # If the id in the provided JWT(Since we need authentication) is not equal to the id in the url
            return Response({'detail': 'Not authorized.'}, status=status.HTTP_403_FORBIDDEN)
        
        # Get the shows id
        show_id = request.data.get("show_Id")
        # Now we have the user's Id and the Show's Id

        #  Validate if the Show exists (checks if the SHOW exists. Not if its a favorite)
        # By using the Show_id to get the corresponding show where the id(PK) is equal to the Show_id
        try:
            show = Show.objects.get(showId=show_id) # Remeber even if the table has showId as PK, django will automatically map it to the id, it does for you
        except Show.DoesNotExist:
            return Response({"error": "Show not found"}, status=404)

        # Now have validated the user and the show, and we have the user Id and the Show Id

        # Create the favorite (or detect if it exists)
        # This checks:
        # Has user (userId) already added show (showId) to favorites?
        # If yes → don’t create a duplicate.
        # If no → create one.
        # This IS the database write.(Call to add it to the database)
        favorite, created = Favorite.objects.get_or_create( # favorite-> favorite object : created -> True or false
            user=request.user,
            show=show
        ) 

        # Send response
        if created:
            return Response({"message": "Favorite added"}, status=201)
        else:
            return Response({"message": "Already exists in favorites"}, status=200)
        
    def delete(self, request, id):

        # Ensure user is deleting their own favorites
        if request.user.id != id:
            return Response({'detail': 'Not authorized.'}, status=403)

        # Get show_id from JSON body
        show_id = request.data.get("show_Id")
        if not show_id:
            return Response({"error": "show_Id is required"}, status=400)

        # Ensure the show itself exists
        try:
            Show.objects.get(showId=show_id)
        except Show.DoesNotExist:
            return Response({"error": "Show not found"}, status=404)

        # Try to delete the favorite relation
        deleted = Favorite.objects.filter(
            user=request.user,
            show_id=show_id
        ).delete()

        # Return response
        if deleted[0] == 0:
            return Response({"message": "Show not in favorites"}, status=404)

        return Response({"message": "Favorite removed"}, status=200)
