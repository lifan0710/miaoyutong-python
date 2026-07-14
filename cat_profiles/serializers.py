from rest_framework import serializers
from .models import CatProfile, CatBreed, CatColor


class CatBreedSerializer(serializers.ModelSerializer):
    class Meta:
        model = CatBreed
        fields = ['id', 'name']


class CatColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = CatColor
        fields = ['id', 'name']


class CatProfileSerializer(serializers.ModelSerializer):
    phone = serializers.SerializerMethodField(read_only=True)
    breed_name = serializers.CharField(source='breed.name', read_only=True)
    color_name = serializers.CharField(source='color.name', read_only=True)
    breed_id = serializers.PrimaryKeyRelatedField(
        queryset=CatBreed.objects.all(), source='breed', write_only=True, allow_null=True, required=False
    )
    color_id = serializers.PrimaryKeyRelatedField(
        queryset=CatColor.objects.all(), source='color', write_only=True, allow_null=True, required=False
    )

    class Meta:
        model = CatProfile
        fields = [
            'id', 'user', 'phone', 'name',
            'breed_id', 'breed_name',
            'gender', 'birthday', 'age', 'weight',
            'color_id', 'color_name',
            'avatar', 'dietary_preference', 'notes', 'personality_type',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['created_at', 'updated_at']

    def get_phone(self, obj):
        if obj.user:
            return obj.user.phone
        return ''
