from rest_framework.routers import DefaultRouter
from .views import IsInstructorViewSets, LessonViewSet

router = DefaultRouter()
router.register('courses', IsInstructorViewSets, basename='instructor-courses')
router.register('lessons', LessonViewSet, basename='lessons')

urlpatterns = router.urls