from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
from cloudinary_storage.storage import VideoMediaCloudinaryStorage
# Create your models here.
class Course(models.Model):
    instructor = models.ForeignKey(User,on_delete=models.CASCADE,related_name='courses')
    title = models.CharField(max_length=255)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='course_thumbnails',

                                  null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    class ContentType(models.TextChoices):
        VIDEO = 'video', 'Video'
        PDF = 'pdf', 'PDF'
        QUIZ = 'quiz', 'Quiz'

    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='lessons')
    title = models.CharField(max_length=255)
    hls_url = models.URLField(blank=True, null=True)
    video = models.FileField(upload_to='lesson_videos/',
                             storage=VideoMediaCloudinaryStorage(),
                             null=True,blank=True)
    content_pdf = models.FileField(upload_to='lesson_pdf/',
                                   storage=VideoMediaCloudinaryStorage(),
                                   null=True,blank=True)
    order = models.PositiveIntegerField(default=0)
    content_type = models.CharField(
        max_length=20,
        choices=ContentType.choices
    )
    class Meta:
        ordering = ['order']

