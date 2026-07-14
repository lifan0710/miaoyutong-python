from rest_framework import serializers
from .models import User, SmsCode


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'phone', 'nickname', 'avatar', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class RegisterSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=11, min_length=11)
    password = serializers.CharField(max_length=128, min_length=6)
    code = serializers.CharField(max_length=6, required=False, allow_blank=True)
    nickname = serializers.CharField(max_length=50, required=False, allow_blank=True)

    def validate_phone(self, value):
        if not value.isdigit() or len(value) != 11:
            raise serializers.ValidationError('请输入正确的11位手机号')
        if User.objects.filter(phone=value).exists():
            raise serializers.ValidationError('该手机号已注册')
        return value

    def create(self, validated_data):
        code = validated_data.pop('code', '')
        nickname = validated_data.pop('nickname', '')
        phone = validated_data['phone']
        password = validated_data['password']
        user = User.objects.create_user(
            phone=phone,
            password=password,
            username=phone,
            nickname=nickname or f'猫友{phone[-4:]}'
        )
        return user


class PasswordLoginSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=11)
    password = serializers.CharField(max_length=128)

    def validate(self, attrs):
        phone = attrs.get('phone')
        password = attrs.get('password')
        try:
            user = User.objects.get(phone=phone)
        except User.DoesNotExist:
            raise serializers.ValidationError('手机号未注册')
        if not user.check_password(password):
            raise serializers.ValidationError('密码错误')
        if not user.is_active:
            raise serializers.ValidationError('账号已被禁用')
        attrs['user'] = user
        return attrs


class SmsLoginSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=11)
    code = serializers.CharField(max_length=6)

    def validate(self, attrs):
        phone = attrs.get('phone')
        code = attrs.get('code')
        # 开发模式：验证码为 '888888' 时视为万能码
        if code == '888888':
            user, created = User.objects.get_or_create(
                phone=phone,
                defaults={'username': phone, 'nickname': f'猫友{phone[-4:]}'}
            )
            attrs['user'] = user
            return attrs
        # 正常验证码校验
        sms = SmsCode.objects.filter(phone=phone, code=code, is_used=False).order_by('-created_at').first()
        if not sms or not sms.is_valid():
            raise serializers.ValidationError('验证码无效或已过期')
        sms.is_used = True
        sms.save()
        user, created = User.objects.get_or_create(
            phone=phone,
            defaults={'username': phone, 'nickname': f'猫友{phone[-4:]}'}
        )
        attrs['user'] = user
        return attrs


class SendSmsSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=11, min_length=11)

    def validate_phone(self, value):
        if not value.isdigit() or len(value) != 11:
            raise serializers.ValidationError('请输入正确的11位手机号')
        return value
