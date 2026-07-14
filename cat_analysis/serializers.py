from rest_framework import serializers
from .models import AnalysisRecord

class AnalysisRecordSerializer(serializers.ModelSerializer):
    emotion_display = serializers.CharField(source='get_emotion_display', read_only=True)
    class Meta:
        model = AnalysisRecord
        fields = '__all__'
