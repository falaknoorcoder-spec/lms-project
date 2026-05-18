from rest_framework import viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response

from .serializers import *
from .permissions import  *

# Create your views here.

class IsInstructorViewSets(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [IsInstructor,IsCourseOwner]
    parser_classes = [MultiPartParser,FormParser]

    def get_queryset(self):
        return Course.objects.filter(instructor = self.request.user)

    def perform_create(self, serializer):
        serializer.save(instructor = self.request.user)


class LessonViewSet(viewsets.ModelViewSet):
    serializer_class = LessonSerializer
    permission_classes = [IsInstructor]
    parser_classes = [MultiPartParser,FormParser]

    def get_queryset(self):
        return Lesson.objects.filter(course__instructor=self.request.user)
