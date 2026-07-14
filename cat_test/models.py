from django.db import models


class TestQuestion(models.Model):
    question_text = models.TextField('问题内容')
    order = models.IntegerField('排序', default=0)
    is_active = models.BooleanField('启用', default=True)

    class Meta:
        verbose_name = '测试问题'
        verbose_name_plural = verbose_name
        ordering = ['order']


class TestOption(models.Model):
    PERSONALITY_TYPES = [('lazy', '慵懒型'), ('active', '活泼型'), ('independent', '独立型'),
                         ('clingy', '粘人型'), ('timid', '胆小型'), ('dominant', '霸道型')]
    question = models.ForeignKey(TestQuestion, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField('选项内容', max_length=200)
    personality_type = models.CharField('对应性格', max_length=20, choices=PERSONALITY_TYPES)
    score = models.IntegerField('分值', default=1)


class TestResult(models.Model):
    cat_name = models.CharField('猫咪名字', max_length=50)
    personality_type = models.CharField('性格类型', max_length=20)
    personality_name = models.CharField('性格名称', max_length=50)
    description = models.TextField('描述', blank=True, default='')
    advice = models.TextField('喂养建议', blank=True, default='')
    score_detail = models.JSONField('得分详情', default=dict, blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '测试结果'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']
