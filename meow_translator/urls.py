from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from cat_profiles.views import CatProfileViewSet, CatBreedViewSet, CatColorViewSet
from cat_community.views import CommunityPostViewSet, CommentViewSet
from cat_audio.views import CatAudioViewSet
from cat_test.views import TestQuestionViewSet, TestResultViewSet
from cat_analysis.views import AnalysisRecordViewSet
from accounts.views import register, password_login, sms_login, send_sms, user_profile

router = DefaultRouter()
router.register('cat-profiles', CatProfileViewSet, basename='cat-profile')
router.register('cat-breeds', CatBreedViewSet, basename='cat-breed')
router.register('cat-colors', CatColorViewSet, basename='cat-color')
router.register('community-posts', CommunityPostViewSet, basename='community-post')
router.register('comments', CommentViewSet, basename='comment')
router.register('cat-audios', CatAudioViewSet, basename='cat-audio')
router.register('test-questions', TestQuestionViewSet, basename='test-question')
router.register('test-results', TestResultViewSet, basename='test-result')
router.register('analysis-records', AnalysisRecordViewSet, basename='analysis-record')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    # 认证接口
    path('api/auth/register/', register, name='auth-register'),
    path('api/auth/login/', password_login, name='auth-login'),
    path('api/auth/sms-login/', sms_login, name='auth-sms-login'),
    path('api/auth/send-sms/', send_sms, name='auth-send-sms'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='auth-refresh'),
    path('api/user/profile/', user_profile, name='user-profile'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) if settings.DEBUG else []
