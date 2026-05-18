from django.urls import include,path
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('my_learning',EnrollmentViewSet,basename='Enrollment')


urlpatterns = [
    path('',include(router.urls)),
    path('progress/',ProgressCreateApiView.as_view())
]