from django.db import models


class CatAudio(models.Model):
    CATEGORY_CHOICES = [('need', '需求类'), ('emotion', '情绪类'), ('behavior', '行为类'), ('social', '社交类')]
    name = models.CharField('名称', max_length=100)
    description = models.TextField('描述', blank=True, default='')
    category = models.CharField('分类', max_length=20, choices=CATEGORY_CHOICES, default='need')
    audio_file = models.FileField('音频文件', upload_to='cat_audios/', blank=True, null=True)
    duration = models.FloatField('时长(秒)', default=0)
    icon = models.CharField('图标', max_length=50, default='🐱')
    is_active = models.BooleanField('启用', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '猫语音频'
        verbose_name_plural = verbose_name
        ordering = ['category', 'name']

    def __str__(self):
        return self.name
