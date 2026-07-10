"""
URL configuration for keamanan_data project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from data import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path("login_tidakaman/", views.tidakaman,name="tidakaman"),
    path("login_aman/", views.login_aman,name="aman"),

    path("logout-aman/", views.logout_aman,name="logout_aman"),
    path("logout-tidak-aman/", views.logout_tidakAman,name="logout_tidakAaman"),
    
    path('pemasaran-leads-lemah/', views.pencahrian_leads_lemah, name='leadslemah'),
    path('pemasaran-leads-kuat/', views.pencahrian_leads_kuat, name='leadskuat'),
    
    path('pemasaran/promo/lemah/', views.promo_lemah, name='promo_lemah'),
    path('pemasaran/promo/kuat/', views.promo_kuat, name='promo_kuat'),
]
