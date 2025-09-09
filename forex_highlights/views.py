from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from bs4 import BeautifulSoup
from allauth.account.views import SignupView, LoginView
from django.conf import settings

from .forms import BuyCurrencyForm
from .models import RealTimeForex, HistoricalForex, OutputForex, Transaction
from .services import get_live, get_historical

class CustomLoginView(LoginView):
    template_name = 'custom_login.html'

class CustomSignupView(SignupView):
    template_name = 'custom_signup.html'

def _available_currencies_from_table():
    html_table = """<table>...your static table here...</table>"""
    soup = BeautifulSoup(html_table, 'html.parser')
    rows = soup.find_all('tr')[1:]  # Skip header
    return [row.find_all('td')[0].text.strip() for row in rows]

def highlights(request):
    context = {}
    try:
        real_time_data = get_live()                  # cached
        historical_data = get_historical()           # cached
        output_data = real_time_data                 # your code treated output as live

        available_currencies = _available_currencies_from_table()

        # store only what you need; keep session small
        request.session['available_currencies'] = available_currencies

        context.update({
            'real_time_data': real_time_data,
            'historical_data': historical_data,
            'output_data': output_data,
            'available_currencies': available_currencies,
        })
    except Exception as e:
        messages.warning(request, f"Prices temporarily unavailable: {e}")
        context['error'] = str(e)

    return render(request, 'forex_highlights/highlights.html', context)

@login_required
def transaction_history(request):
    tx = Transaction.objects.filter(user=request.user).order_by('-timestamp')
    return render(request, 'forex_highlights/transaction_history.html', {'transactions': tx})

@login_required
def buy_currency(request):
    available = request.session.get('available_currencies', [])
    form = BuyCurrencyForm(request.POST or None, available_currencies=available)

    if request.method == 'POST' and form.is_valid():
        Transaction.objects.create(
            user=request.user,
            base_currency=form.cleaned_data['base_currency'],
            target_currency=form.cleaned_data['target_currency'],
            amount=form.cleaned_data['amount_to_buy'],
            status='Completed',
        )
        messages.success(request, "Transaction recorded (demo).")
        return redirect('transaction_history')

    return render(request, 'forex_highlights/buy_currency.html', {'form': form})
