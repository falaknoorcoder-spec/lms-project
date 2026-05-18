from django.db import models
from courses.models import Course
from django.conf import settings

# Create your models here.

class ForumPost(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='forum_post')
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='forum_post')
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} by {self.author.username}'

class ForumReply(models.Model):
    post = models.ForeignKey(ForumPost,on_delete=models.CASCADE,related_name='forum_reply')
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='author_reply')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author.username} reply {self.content}'
