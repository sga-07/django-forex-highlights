from django.shortcuts import render
from django.shortcuts import render
from .models import Transaction
from django.contrib.auth.decorators import login_required

# Create your views here.
# views.py

from django.shortcuts import render, redirect
from django.conf import settings
import stripe
from django.shortcuts import render
from allauth.account.views import SignupView
from allauth.account.views import LoginView


stripe.api_key = settings.STRIPE_SECRET_KEY


class CustomLoginView(LoginView):
    template_name = 'custom_login.html'


class CustomSignupView(SignupView):
    template_name = 'custom_signup.html'  # Create this template in the next step


@login_required
def stripe_payment(request):
    if request.method == 'POST':
        amount = int(request.POST['amount'])  # Get amount from the form
        currency = 'usd'  # Change to the desired forex exchange currency code

        # Create a payment intent with Stripe
        intent = stripe.PaymentIntent.create(
            amount=amount * 100,  # Stripe uses amounts in cents
            currency=currency,
        )

        # Save the transaction to the database
        Transaction.objects.create(
            user=request.user,
            amount=amount,
            currency=currency,
            status='completed'  # You can adjust the status based on your workflow
        )

        return redirect('transaction_history')
        client_secret = intent.client_secret

    # Pass client_secret to the template
    return render(request, 'stripe_payment.html', {'client_secret': client_secret})
    return render(request, 'stripe_payment.html')


def home(request):
    return render(request, 'coinex_app/home.html')


# views.py


@login_required
def transaction_history(request):
    # Query the database for transactions related to the currently authenticated user
    transactions = Transaction.objects.filter(user=request.user)

    # Render the transaction_history.html template and pass the list of transactions to it
    return render(request, 'transaction_history.html', {'transactions': transactions})
