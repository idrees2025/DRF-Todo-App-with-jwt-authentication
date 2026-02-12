from rest_framework import generics,permissions,status
from app.models import Todo
from rest_framework.views import APIView,Http404
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from app.serializeers import TodoSerializer,RegisterSerializer,LoginSerializer
# Create your views here...

class RegisterView(generics.ListCreateAPIView):
    permission_classes=[permissions.AllowAny]
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class LoginView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class=LoginSerializer

    def post(self,request,*args, **kwargs):
        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(username=username,password=password)
        if user is not None:
            refresh=RefreshToken.for_user(user)
            return Response({'Refresh':str(refresh),
                             'access':str(refresh.access_token)})
        else:
            return Response({'error':'invalid username and password'},status=401)

# class TodoListView(generics.ListCreateAPIView):
#     queryset = Todo.objects.all()
#     permission_classes = [permissions.IsAuthenticated]
#     serializer_class = TodoSerializer

#     def get_queryset(self):
#         if self.request.user.is_superuser:
#             return Todo.objects.all()
#         elif not self.request.user.is_superuser:
#             return Todo.objects.filter(user=self.request.user)

class TodoListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self,request,*args, **kwargs):
        if request.user.is_superuser:
            todos=Todo.objects.all()
        elif not request.user.is_superuser:
            todos=Todo.objects.filter(user=request.user)
        serializer=TodoSerializer(todos,many=True)
        return Response(serializer.data)
    def post(self,request,*args, **kwargs):
        serializer=TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class TodoGetView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self,pk):
        try:
            queryset=Todo.objects.get(pk=pk)
            return queryset
        except Todo.DoesNotExist:
            Http404
            
    def get(self,request,pk,*args, **kwargs):
        todo=self.get_object(pk=pk)
        serializer=TodoSerializer(todo)
        return Response(serializer.data)
    
    def put(self,request,pk,*args, **kwargs):
        todo=self.get_object(pk=pk)
        serializer=TodoSerializer(todo,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    
    def delete(self,request,pk,*args, **kwargs):
        todo=self.get_object(pk=pk)
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)