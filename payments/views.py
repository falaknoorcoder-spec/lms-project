import stripe
from django.conf import settings
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
User = settings.AUTH_USER_MODEL
stripe.api_key = settings.STRIPE_SECRET_KEY

# Create your views here.


# 1. Generate Checkout URL
class CreateCheckoutSessionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # Create a new subscription checkout window
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price': "price_1TYK6MINBucqAgYiViC6a7We", # Replace with real Stripe Price ID
                    'quantity': 1,
                }],
                mode='subscription',
                success_url='https://yourfrontend.com{CHECKOUT_SESSION_ID}',
                cancel_url='https://yourfrontend.com',
                client_reference_id=request.user.id, # Map Stripe customer to Django DB User
            )
            return Response({'checkout_url': checkout_session.url})
        except Exception as e:
            return Response({'error': str(e)}, status=400)