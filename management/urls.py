from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.platform_dashboard, name='platform_dashboard'),
    path('labourers/', views.comprehensive_labour_registry, name='comprehensive_labour_registry'),
]
