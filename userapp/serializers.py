from rest_framework import serializers
from userapp.models import User,TaskModel

class Registerserializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ["username","email","password"]

    def create(self, validated_data):

        user = User.objects.create_user(username=validated_data['username'],
                                        password=validated_data['password'],
                                        email = validated_data['email'])
        

class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model = TaskModel

        exclude = ('user',)
