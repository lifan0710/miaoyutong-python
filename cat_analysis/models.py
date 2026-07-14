from django.db import models


class AnalysisRecord(models.Model):
    EMOTION_CHOICES = [
        ('happy', '开心'),
        ('hungry', '饥饿'),
        ('angry', '生气'),
        ('curious', '好奇'),
        ('sleepy', '困倦'),
        ('fearful', '害怕'),
        ('affectionate', '亲昵'),
        ('anxious', '焦虑'),
    ]
    audio_file = models.FileField('录音文件', upload_to='analysis_audios/', blank=True, null=True)
    emotion = models.CharField('情绪', max_length=20, choices=EMOTION_CHOICES, default='happy')
    confidence = models.FloatField('置信度', default=0)
    description = models.TextField('分析描述', blank=True, default='')
    waveform_data = models.JSONField('声波数据', default=list, blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '分析记录'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.get_emotion_display()} - {self.created_at:%Y-%m-%d %H:%M}'
