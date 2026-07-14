from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import TestQuestion, TestOption, TestResult
from .serializers import TestQuestionSerializer, TestResultSerializer

PERSONALITY_INFO = {
    'lazy':        {'name': '慵懒型', 'description': '你的猫咪是一只典型的慵懒型猫咪，喜欢睡觉和享受慢生活。', 'advice': '为慵懒型猫咪提供舒适的休息环境，准备柔软的猫窝和温暖的毯子。注意控制饮食，避免过度肥胖。'},
    'active':      {'name': '活泼型', 'description': '你的猫咪精力充沛，好奇心强，喜欢探索和玩耍。', 'advice': '为活泼型猫咪准备丰富的玩具和攀爬架，每天安排固定的互动游戏时间。'},
    'independent': {'name': '独立型', 'description': '你的猫咪性格独立，有自己的想法和空间需求。', 'advice': '尊重独立型猫咪的个人空间，不要强迫互动。提供高处休息点让它们可以观察周围环境。'},
    'clingy':      {'name': '粘人型', 'description': '你的猫咪非常依赖你，喜欢时刻陪伴在身边。', 'advice': '给予粘人型猫咪足够的关注和陪伴，但也要逐步培养它们的独立性，避免分离焦虑。'},
    'timid':       {'name': '胆小型', 'description': '你的猫咪性格谨慎，对陌生环境和声音比较敏感。', 'advice': '为胆小型猫咪提供安全的躲避空间，新环境要慢慢适应。避免突然的噪音和惊吓。'},
    'dominant':    {'name': '霸道型', 'description': '你的猫咪是家里的小霸王，喜欢掌控一切。', 'advice': '霸道型猫咪需要明确的规则和界限。保持训练的一致性，用正面强化引导好行为。'},
}

class TestQuestionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TestQuestion.objects.filter(is_active=True).order_by('order')
    serializer_class = TestQuestionSerializer

class TestResultViewSet(viewsets.ModelViewSet):
    queryset = TestResult.objects.all()
    serializer_class = TestResultSerializer

    @action(detail=False, methods=['post'])
    def calculate(self, request):
        answers = request.data.get('answers', {})
        cat_name = request.data.get('cat_name', '')
        scores = {'lazy': 0, 'active': 0, 'independent': 0, 'clingy': 0, 'timid': 0, 'dominant': 0}
        for _, opt_id in answers.items():
            try:
                opt = TestOption.objects.get(id=opt_id)
                scores[opt.personality_type] += opt.score
            except TestOption.DoesNotExist:
                continue
        main = max(scores, key=scores.get)
        info = PERSONALITY_INFO.get(main, {})
        result = TestResult.objects.create(cat_name=cat_name, personality_type=main,
            personality_name=info.get('name', ''), description=info.get('description', ''),
            advice=info.get('advice', ''), score_detail=scores)
        return Response(TestResultSerializer(result).data)
