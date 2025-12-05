from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Welcome!</h1><p>Your Django project is running successfully 🚀</p>")

# All Python App urls 
urlpatterns = [
    path('', index), 
    path('admin/', admin.site.urls), # Built in App
    path('api/accounts/', include('accounts.urls')), # Custom App for user authentication
    path('api/shows/', include('shows.urls')), # Custom App for Movies and TvShows
]
