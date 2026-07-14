from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    """自定义用户模型：手机号作为唯一标识"""
    phone = models.CharField('手机号', max_length=11, unique=True, db_index=True)
    nickname = models.CharField('昵称', max_length=50, blank=True, default='')
    avatar = models.ImageField('头像', upload_to='user_avatars/', blank=True, null=True)

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = verbose_name
        ordering = ['-date_joined']

    def __str__(self):
        return f'{self.phone} ({self.nickname or "未设置昵称"})'


class SmsCode(models.Model):
    """短信验证码"""
    phone = models.CharField('手机号', max_length=11, db_index=True)
    code = models.CharField('验证码', max_length=6)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    expires_at = models.DateTimeField('过期时间')
    is_used = models.BooleanField('已使用', default=False)

    class Meta:
        verbose_name = '短信验证码'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def is_valid(self):
        return not self.is_used and timezone.now() < self.expires_at
