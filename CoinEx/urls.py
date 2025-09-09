"""
URL configuration for CoinEx project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from coinex_app.views import home
from django.urls import path
from django.urls import path, include
from coinex_app.views import transaction_history, stripe_payment, home
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from coinex_app.views import CustomSignupView, CustomLoginView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('transaction_history/', transaction_history, name='transaction_history'),
    path('stripe_payment/', stripe_payment, name='stripe_payment'),
    path('accounts/', include('allauth.urls')),
    path('accounts/login/', CustomLoginView.as_view(), name='custom_login'),
    path('accounts/signup/', CustomSignupView.as_view(), name='custom_signup'),
    path('accounts/logout/', LogoutView.as_view(template_name='custom_logout.html'), name='custom_logout'),

    path('', include('forex_highlights.urls')),

]
