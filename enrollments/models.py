from django.db import models
from django.contrib.auth import get_user_model

from courses.models import Course,Lesson


User = get_user_model()

# Create your models here.

class Enrollment(models.Model):
    student = models.ForeignKey(User,on_delete=models.CASCADE,related_name='enrollments')
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ['student','course']

    def __str__(self):
        return f'{self.student.username} enroll in course {self.course.title}'

class Progress(models.Model):
    enrollment = models.ForeignKey(Enrollment,on_delete=models.CASCADE,related_name='progress_check')
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['enrollment','lesson']


