from django.shortcuts import render
from rest_framework import generics
from .models import Professor , Classe ,Cours ,Ecole
from .serializers import ProfessorSerializer ,CoursSerializer ,ClasseSerializer , EcoleSerializer
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django.http import Http404
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.serializers import AuthTokenSerializer


@api_view(['POST'])
def obtain_auth_token(request):
    serializer = AuthTokenSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    token, created = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'id': user.id})

class ProfessorListCreateView(generics.ListCreateAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer



class ProfessorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer

    def put(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

@api_view(['GET', 'POST'])
def professor_list(request):
    if request.method == 'GET':
        professors = Professor.objects.all()
        serializer = ProfessorSerializer(professors, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProfessorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def professor_detail(request, pk):
    try:
        professor = Professor.objects.get(pk=pk)
    except Professor.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ProfessorSerializer(professor)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ProfessorSerializer(professor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        professor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
  

class CoursListCreateView(generics.ListCreateAPIView):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer


class CoursRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer


class CoursCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None):
        cours = Cours.objects.all()
        serializer = CoursSerializer(cours, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = CoursSerializer(data=request.data)
        if serializer.is_valid():
            classe_ids = request.data.get('classes_concernees')  # Récupérer les ID des classes concernées depuis la demande
            new_cours = serializer.save(professor=request.user)

            if classe_ids:
                classes_concernees = Classe.objects.filter(pk__in=classe_ids)
                new_cours.concernee.set(classes_concernees)  # Lier les classes concernées au nouveau cours

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk, format=None):
        try:
            cours = Cours.objects.get(pk=pk)
        except Cours.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CoursSerializer(cours, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        try:
            cours = Cours.objects.get(pk=pk)
        except Cours.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        cours.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ClasseCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Classe.objects.get(pk=pk)
        except Classe.DoesNotExist:
            raise Http404

    def get(self, request, pk=None, format=None):
        if pk:
            classe = self.get_object(pk)
            serializer = ClasseSerializer(classe)
            return Response(serializer.data)
        else:
            classes = Classe.objects.all()
            serializer = ClasseSerializer(classes, many=True)
            return Response(serializer.data)

    def post(self, request, format=None):
        serializer = ClasseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None, format=None):
        classe = self.get_object(pk)
        serializer = ClasseSerializer(classe, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None, format=None):
        classe = self.get_object(pk)
        classe.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
# view concernant les ecoles
class EcoleAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Ecole.objects.get(pk=pk)
        except Ecole.DoesNotExist:
            raise Http404

    def get(self, request, pk=None, format=None):
        if pk:
            ecole = self.get_object(pk)
            serializer = EcoleSerializer(ecole)
            return Response(serializer.data)
        else:
            ecoles = Ecole.objects.all()
            serializer = EcoleSerializer(ecoles, many=True)
            return Response(serializer.data)

    def post(self, request, format=None):
        data = request.data
        enseignant_id = self.request.user.id
        ecole_serializer = EcoleSerializer(data=data)
        if ecole_serializer.is_valid():
            ecole = ecole_serializer.save()
            ecole.enseigner.add(enseignant_id)
            serializer = EcoleSerializer(ecole)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(ecole_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None, format=None):
        ecole = self.get_object(pk)
        serializer = EcoleSerializer(ecole, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None, format=None):
        ecole = self.get_object(pk)
        ecole.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
