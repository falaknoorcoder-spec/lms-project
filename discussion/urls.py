from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('post',ForumPostViewSet,basename='forum_post')
router.register('reply',ForumReplyViewSet,basename='forum_reply')
urlpatterns = router.urls