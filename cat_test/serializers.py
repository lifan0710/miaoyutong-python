from rest_framework import serializers
from .models import TestQuestion, TestOption, TestResult

class TestOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestOption
        fields = ['id', 'option_text', 'personality_type', 'score']

class TestQuestionSerializer(serializers.ModelSerializer):
    options = TestOptionSerializer(many=True, read_only=True)
    class Meta:
        model = TestQuestion
        fields = ['id', 'question_text', 'order', 'options']

class TestResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestResult
        fields = '__all__'
