from rest_framework import serializers
from .models import *

class ForumReplySerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username',read_only=True)
    class Meta:
        model = ForumReply
        fields = ['id','author_name','content','post']
        extra_kwarg = {
            'post':{'write_only':True}
        }




class ForumPostSerializer(serializers.ModelSerializer):
    forum_reply = ForumReplySerializer(many=True,read_only=True)
    author_name = serializers.CharField(source='author.username',read_only=True)

    class Meta:
        model = ForumPost
        fields = ['id','course','author_name','title','content','forum_reply']

