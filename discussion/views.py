from rest_framework.permissions import IsAuthenticated

from .models import *
from .serializers import  *
from rest_framework import viewsets

# Create your views here.

class ForumPostViewSet(viewsets.ModelViewSet):
    serializer_class = ForumPostSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def get_queryset(self):
        qs = ForumPost.objects.all()
        course_id = self.request.query_params.get('course_id')
        if not course_id is None:
            qs = qs.filter(course = course_id)
        return qs


class ForumReplyViewSet(viewsets.ModelViewSet):
    serializer_class = ForumReplySerializer
    permission_classes = [IsAuthenticated]
    queryset = ForumReply.objects.all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)