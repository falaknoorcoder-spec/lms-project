from rest_framework import viewsets, generics
from django.contrib.auth import get_user_model
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import AllowAny, IsAuthenticated

User = get_user_model()
from .serializers import RegisterSerializers


# Create your views here.
class RegisterApiView(generics.CreateAPIView):
    model = User
    serializer_class = RegisterSerializers
    permission_classes = [AllowAny]

class UserProfileView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializers
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

