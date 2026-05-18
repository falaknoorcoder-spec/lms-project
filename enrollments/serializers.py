from rest_framework import serializers
from .models import  *

class ProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Progress
        fields = ['enrollment','lesson','completed_at']

    def create(self, validated_data):
        lesson = validated_data.get('lesson')
        enrollment = validated_data.get('enrollment')
        if enrollment.course.lessons.filter(id = lesson.id ).exists():
            progress,create = Progress.objects.get_or_create(**validated_data)
            return progress
        raise serializers.ValidationError('course  does not contain this lesson')

class EnrollmentSerializer(serializers.ModelSerializer):
    progress_percentage = serializers.SerializerMethodField()
    student = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = Enrollment
        fields = ['student','course','completed','progress_percentage']
        read_only_fields = ['student']

    def get_progress_percentage(self,obj):
        total_lesson = obj.course.lessons.count()
        if total_lesson == 0:
            return 0
        completed_lesson = obj.progress_check.count()
        return  round((completed_lesson / total_lesson) * 100, 2)
