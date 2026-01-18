from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from userapp.serializers import Registerserializer,TaskSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from rest_framework.authentication import BasicAuthentication
from userapp.models import TaskModel
from django.shortcuts import get_object_or_404
# Create your views here.

class RegisterAPIVIEW(APIView):

    permission_classes = [AllowAny]

    
    def post(self, request):

        user_serialzer = Registerserializer(data = request.data)

        if user_serialzer.is_valid():

          user_serialzer.save()

          return Response(user_serialzer.data, status=status.HTTP_201_CREATED)
        
        return Response(user_serialzer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class LoginApiView(APIView):

    permission_classes = []

    authentication_classes = [BasicAuthentication]

    def post(self, request):

        user = request.user

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "login successfull",
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        }, status=status.HTTP_200_OK)
    
# create task

class TaskaddList(APIView):

    permission_classes = [IsAuthenticated]

    authentication_classes = [JWTAuthentication]

    def post(self, request):

        serializer = TaskSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save(user = request.user)

            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

# viewtask
    def get(self, request):

        data = TaskModel.objects.filter(user = request.user)

        serializer = TaskSerializer(data, many = True)

        return Response(serializer.data, status=status.HTTP_200_OK)
    
# update and delete
class UpdateDeleteView(APIView):
        
    authentication_classes = [JWTAuthentication]

    permission_classes = [IsAuthenticated]

    def put(self, request, **kwargs):

        id = kwargs.get('pk')

        product_item = get_object_or_404(

            TaskModel,id=id,user=request.user
        )

        serializer = TaskSerializer(product_item, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self, request,**kwargs):

        id = kwargs.get('pk')

        task_item = TaskModel.objects.filter(id=id,user = request.user)

        task_item.delete()

        return Response({"message":"item deleted successfully"})
    

    



    

    



    


    

    


    


