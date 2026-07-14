from django.db import models
from django.conf import settings


class CatBreed(models.Model):
    """猫咪品种字典"""
    name = models.CharField('品种名称', max_length=50, unique=True)
    order = models.IntegerField('排序', default=0)

    class Meta:
        verbose_name = '猫咪品种'
        verbose_name_plural = verbose_name
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class CatColor(models.Model):
    """猫咪毛色字典"""
    name = models.CharField('毛色名称', max_length=50, unique=True)
    order = models.IntegerField('排序', default=0)

    class Meta:
        verbose_name = '猫咪毛色'
        verbose_name_plural = verbose_name
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class CatProfile(models.Model):
    GENDER_CHOICES = [('unknown', '未知'), ('male', '公'), ('female', '母')]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cat_profiles',
        verbose_name='所属用户',
        null=True,
        blank=True,
    )
    name = models.CharField('名字', max_length=50)
    breed = models.ForeignKey(CatBreed, on_delete=models.SET_NULL, verbose_name='品种', null=True, blank=True)
    gender = models.CharField('性别', max_length=10, choices=GENDER_CHOICES, default='unknown')
    birthday = models.DateField('生日', null=True, blank=True)
    age = models.FloatField('年龄(岁)', default=0, blank=True, null=True)
    weight = models.FloatField('体重(kg)', default=0, blank=True, null=True)
    color = models.ForeignKey(CatColor, on_delete=models.SET_NULL, verbose_name='毛色', null=True, blank=True)
    avatar = models.ImageField('头像', upload_to='cat_avatars/', blank=True, null=True)
    dietary_preference = models.CharField('饮食偏好', max_length=200, blank=True, default='')
    notes = models.TextField('备注', blank=True, default='')
    personality_type = models.CharField('性格类型', max_length=50, blank=True, default='')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '猫咪档案'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.name
