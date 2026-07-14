from django.db import models
from django.conf import settings


class CommunityPost(models.Model):
    CATEGORY_CHOICES = [('daily', '日常'), ('qa', '问答'), ('activity', '活动'), ('follow', '关注')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts', verbose_name='作者', null=True, blank=True)
    title = models.CharField('标题', max_length=200)
    content = models.TextField('内容')
    category = models.CharField('分类', max_length=20, choices=CATEGORY_CHOICES, default='daily')
    author = models.CharField('作者名', max_length=50, default='匿名猫友')
    images = models.JSONField('图片', default=list, blank=True)
    likes_count = models.IntegerField('点赞数', default=0)
    comments_count = models.IntegerField('评论数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '社区帖子'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']


class Comment(models.Model):
    post = models.ForeignKey(CommunityPost, on_delete=models.CASCADE, related_name='comments', verbose_name='帖子')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments', verbose_name='评论者', null=True, blank=True)
    content = models.TextField('内容')
    author = models.CharField('作者名', max_length=50, default='匿名猫友')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '评论'
        verbose_name_plural = verbose_name
        ordering = ['created_at']
