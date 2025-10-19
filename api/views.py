from django.shortcuts import render
from .models import Profile
from .serializers import ProfileSerializer
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
# Create your views here.

class ProfileView(APIView):
    def post(self, request, format=None):
        serializer = ProfileSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Resume uploaded successfully",
                          "candidates": serializer.data},
                          status=status.HTTP_201_CREATED)
        return Response(serializer.errors)

    def get(self, request, format=None):
        candidates = Profile.objects.all()          #gives the all model fields in list format
        serializer = ProfileSerializer(candidates, many=True) #serialized list format filed to python dict like json format
        return Response({"status":"success",         # Response funciton passes serialized data as serializes.data to frontend
                          "candidates": serializer.data},
                          status=status.HTTP_200_OK)