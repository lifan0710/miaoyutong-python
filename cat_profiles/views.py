from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response

from .models import CatProfile, CatBreed, CatColor
from .serializers import CatProfileSerializer, CatBreedSerializer, CatColorSerializer


class CatBreedViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CatBreed.objects.all()
    serializer_class = CatBreedSerializer
    permission_classes = [AllowAny]


class CatColorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CatColor.objects.all()
    serializer_class = CatColorSerializer
    permission_classes = [AllowAny]


class CatProfileViewSet(viewsets.ModelViewSet):
    queryset = CatProfile.objects.all()
    serializer_class = CatProfileSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = CatProfile.objects.select_related('breed', 'color').all()
        mine = self.request.query_params.get('mine')
        if mine == '1' and self.request.user.is_authenticated:
            return qs.filter(user=self.request.user)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def bind(self, request, pk=None):
        """将档案绑定到当前用户"""
        profile = self.get_object()
        if profile.user is not None:
            return Response({'detail': '该档案已绑定用户'}, status=status.HTTP_400_BAD_REQUEST)
        profile.user = request.user
        profile.save()
        return Response(CatProfileSerializer(profile).data)

    @action(detail=True, methods=['post'])
    def unbind(self, request, pk=None):
        """解除档案与当前用户的绑定"""
        profile = self.get_object()
        if profile.user != request.user:
            return Response({'detail': '无权解除绑定'}, status=status.HTTP_403_FORBIDDEN)
        profile.user = None
        profile.save()
        return Response(CatProfileSerializer(profile).data)

    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def upload_avatar(self, request, pk=None):
        """上传猫咪头像"""
        profile = self.get_object()
        if profile.user != request.user:
            return Response({'detail': '无权上传头像'}, status=status.HTTP_403_FORBIDDEN)
        avatar = request.FILES.get('avatar')
        if not avatar:
            return Response({'detail': '未提供头像文件'}, status=status.HTTP_400_BAD_REQUEST)
        profile.avatar = avatar
        profile.save()
        return Response(CatProfileSerializer(profile).data)
