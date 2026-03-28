from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import TaskSerializer
from .models import Task



class TaskAPIView(APIView):

    def get(self, request):
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save
            return Response (serializer.data)
        return Response (serializer.errors)
    

class TaskDetailAPIView(APIView):

    def get(self, request, id):
        task = Task.oblects.all(id=id)
        serializer = TaskSerializer(task)
        return Response (serializer.data)
    
    def put(self, request, id):
        task = Task.objects.all(id=id)
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save
            return Response(serializer.data)
        return Response(serializer.errors)
    

    def delete(self, request, id):
        task = Task.objects.all(id=id)
        task.delete()
        return Response({'message': 'deleted'})
        

   

