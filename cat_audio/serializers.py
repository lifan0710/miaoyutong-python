from rest_framework import serializers
from .models import CatAudio

class CatAudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CatAudio
        fields = '__all__'
