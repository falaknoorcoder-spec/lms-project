from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from certificates.models import Certificate
from certificates.tasks import generate_pdf_certificate_task
from .models import *
from .serializers import EnrollmentSerializer, ProgressSerializer
from rest_framework import viewsets, generics
from courses.models import Lesson


# Create your views here.

class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

    def get_queryset(self):
        return Enrollment.objects.filter(student = self.request.user)

    @action(detail=True,methods=['post'], url_path='complete-lesson')
    def complete_lesson(self,request,pk=None):
        enrollment = self.get_object()
        lesson_id = request.data.get('lesson')
        try:
            lesson = Lesson.objects.get(id = lesson_id,course = enrollment.course)
        except Lesson.DoesNotExist:
            return Response({"error": "Lesson not found in this course"})
        progress,create = Progress.objects.get_or_create(enrollment=enrollment, lesson=lesson)
        total_lesson = enrollment.course.lessons.count()
        completed_lesson = enrollment.progress_check.count()
        if completed_lesson == total_lesson and  not enrollment.completed :
            enrollment.completed = True
            enrollment.save()

            cert, created = Certificate.objects.get_or_create(
                student=enrollment.student,
                course=enrollment.course
            )
            generate_pdf_certificate_task.delay(cert.verification_uuid )

            return Response({"message": "Lesson marked as complete", "course_completed": enrollment.completed})
        return Response({"message": "Lesson is not completed ", "course_completed": enrollment.completed})





class ProgressCreateApiView(generics.CreateAPIView):
    serializer_class = ProgressSerializer
    queryset = Progress.objects.all()