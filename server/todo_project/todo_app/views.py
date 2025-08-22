# from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Todo, User
from .serializers import TodoSerializer, UserSerializer
import hashlib
# from rest_framework.authtoken.models import Token

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Todo views.
@api_view(['GET', 'POST'])
def todo_list(request):
    if request.method == 'GET':
        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['PUT', 'DELETE'])
def todo_details(request, pk):
    try:
        todo = Todo.objects.get(pk=pk)
    except Todo.DoesNotExist:
        return Response({ "err": "todo not found"}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = TodoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == "DELETE":
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
# User views.
@api_view(['POST'])
def login(request):
    name = request.data.get("name")
    password = request.data.get("password")

    try:
        user = User.objects.get(name=name)
        if user.password == hash_password(password):
            serializer = UserSerializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({ "error": "Invalid password" }, status=status.HTTP_400_BAD_REQUEST)
    except User.DoesNotExist:
        return Response({ "error": "User does not exist" })
    
@api_view(['POST'])
def register(request):
    name = request.data.get("name")
    email = request.data.get("email")
    password = request.data.get("password")

    if User.objects.filter(email=email).exists():
        return Response({ "error": "User already exists" }, status=status.HTTP_400_BAD_REQUEST)

    user = User(name=name, email=email, password=hash_password(password))
    user.save()
    serializer = UserSerializer(user)
    return Response(serializer.data, status=status.HTTP_201_CREATED)

    # user = User.objects.create_user(name=name, email=email, password=hash_password(password))
    # token, _ = Token.objects.get_or_create(user=user)

    # return Response({"token": token.key, "username": user.name}, status=status.HTTP_201_CREATED)