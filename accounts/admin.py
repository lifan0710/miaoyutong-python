from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, SmsCode


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('phone', 'nickname', 'is_active', 'date_joined')
    search_fields = ('phone', 'nickname')
    ordering = ('-date_joined',)
    fieldsets = (
        (None, {'fields': ('phone', 'password')}),
        ('个人信息', {'fields': ('nickname', 'avatar')}),
        ('权限', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('日期', {'fields': ('date_joined', 'last_login')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('phone', 'password1', 'password2'),
        }),
    )


@admin.register(SmsCode)
class SmsCodeAdmin(admin.ModelAdmin):
    list_display = ('phone', 'code', 'is_used', 'created_at', 'expires_at')
    list_filter = ('is_used',)
    search_fields = ('phone',)
