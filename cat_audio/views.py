from rest_framework import viewsets
from .models import CatAudio
from .serializers import CatAudioSerializer

class CatAudioViewSet(viewsets.ModelViewSet):
    queryset = CatAudio.objects.filter(is_active=True)
    serializer_class = CatAudioSerializer
