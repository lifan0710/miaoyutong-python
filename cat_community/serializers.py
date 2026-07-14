from rest_framework import serializers
from .models import CommunityPost, Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class CommunityPostSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    phone = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = CommunityPost
        fields = '__all__'

    def get_phone(self, obj):
        if obj.user:
            return obj.user.phone
        return ''
