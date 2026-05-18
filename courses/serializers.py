from rest_framework import serializers
from rest_framework.fields import ReadOnlyField
import cloudinary.uploader
from .models import *

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = [
            'id',
            'title',
            'video',
            'content_pdf',
            'content_type',
            'order',
            'course'
        ]

    def create(self, validated_data):
        lesson = Lesson.objects.create(**validated_data)
        if lesson.video:
            result = cloudinary.uploader.upload(
                lesson.video,
                resource_type="video",
                eager=[
                    {
                        "streaming_profile": "hd",
                        "format": "m3u8"
                    }
                ],
                eager_async=True
            )

            lesson.hls_url = result["eager"][0]["secure_url"]
            lesson.save()

        return lesson

class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True,read_only=True)
    instructor = ReadOnlyField(source='instructor.username')
    class Meta:
        model = Course
        fields = [
            'id',
            'instructor',
            'title',
            'description',
            'thumbnail',
            'created_at',
            'lessons'
        ]


