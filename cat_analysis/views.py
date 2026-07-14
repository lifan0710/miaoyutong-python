import random
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import AnalysisRecord
from .serializers import AnalysisRecordSerializer

EMOTION_INFO = {
    'happy':    {'description': '猫咪发出咕噜声，表示它现在很开心、很满足。', 'emoji': '😺'},
    'hungry':   {'description': '短促而急促的叫声，猫咪可能在表达它饿了。', 'emoji': '😿'},
    'angry':    {'description': '低沉的嘶嘶声，猫咪感到生气或受到威胁。', 'emoji': '😾'},
    'curious':  {'description': '轻快的叽叽声，猫咪发现了有趣的东西。', 'emoji': '🧐'},
    'sleepy':   {'description': '缓慢低沉的呜咽声，猫咪困了想睡觉。', 'emoji': '😴'},
    'fearful':  {'description': '尖锐的叫声，猫咪感到害怕或紧张。', 'emoji': '😨'},
    'affectionate': {'description': '柔和的喵喵声，猫咪在表达对你的爱意。', 'emoji': '🥰'},
    'anxious':  {'description': '断续的叫声，猫咪可能感到不安或焦虑。', 'emoji': '😰'},
}

class AnalysisRecordViewSet(viewsets.ModelViewSet):
    queryset = AnalysisRecord.objects.all()
    serializer_class = AnalysisRecordSerializer

    @action(detail=False, methods=['post'])
    def analyze(self, request):
        emotions = list(EMOTION_INFO.keys())
        emotion = random.choice(emotions)
        confidence = round(random.uniform(0.65, 0.95), 2)
        info = EMOTION_INFO[emotion]
        record = AnalysisRecord.objects.create(emotion=emotion, confidence=confidence, description=info['description'])
        data = AnalysisRecordSerializer(record).data
        data['emoji'] = info['emoji']
        return Response(data)
