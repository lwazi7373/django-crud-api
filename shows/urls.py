from django.urls import path
from .views import * # import all available views 

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('movies/', MoviesView.as_view(), name='movies'),
    path('tvshows/', TvShowsView.as_view(), name='tvshows'),
    path('favorites/<int:id>/', FavoriteView.as_view(), name='favorites'),
    path('selectedshow/<int:id>/', SelectedShowView.as_view(), name='selectedshow'),
]