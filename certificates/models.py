import uuid

from cloudinary_storage.storage import MediaCloudinaryStorage
from django.conf import settings
from django.db import models
from courses.models import Course
# Create your models here.

class Certificate(models.Model):
    verification_uuid = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    student = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='certificate')
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='certificate')
    issued_at = models.DateTimeField(auto_now_add=True)
    pdf_file = models.FileField(upload_to='certificate/',storage=MediaCloudinaryStorage,null=True,blank=True)

    def __str__(self):
        return f'{self.student.email} - {self.course.title}'