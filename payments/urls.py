from django.urls import path
from .views import CreateCheckoutSessionView

urlpatterns = [
    path('create-checkout/', CreateCheckoutSessionView.as_view(), name='stripe_checkout'),
]