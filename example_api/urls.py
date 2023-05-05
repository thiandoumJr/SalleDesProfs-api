"""example_api URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from salleDesProfs.views import (
    ClasseCreateView,
    CoursCreateView,
    ProfessorListCreateView,
    ProfessorRetrieveUpdateDestroyView,
    CoursListCreateView,
    CoursRetrieveUpdateDestroyView,
    EcoleAPIView
)

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('api/professors/', ProfessorListCreateView.as_view(), name='professor_list_create'),
    path('api/professors/<int:pk>/', ProfessorRetrieveUpdateDestroyView.as_view(), name='professor_retrieve_update_destroy'),
    path('api/api-auth/', include('rest_framework.urls', namespace='rest_framework')), 
    path('api/api-token-auth/', obtain_auth_token, name='api_token_auth'),  #url pour obtenir un token   
    path('api/cours/', CoursCreateView.as_view(), name='cours_create'),
    path('api/classes/create/', ClasseCreateView.as_view(), name='classe_create'),
    # path('cours/', CoursListCreateView.as_view(), name='cours_list_create'),
    path('api/cours/<int:pk>/', CoursRetrieveUpdateDestroyView.as_view(), name='cours_retrieve_update_destroy'),
    # path('cours/create/', CoursCreateView.as_view(), name='cours_create'),
    path('api/ecoles/', EcoleAPIView.as_view(), name='ecole_api'),
    # path('api/api-token-auth/', obtain_auth_token, name='api_token_auth'),


]
