from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('costumes/', views.costumes_view, name='costumes'),
    path('wigs/', views.wigs_view, name='wigs'),
    path('lingerie/', views.lingerie_view, name='lingerie'),
    path('accessories/', views.accessories_view, name='accessories'),
    path('shoes/', views.shoes_view, name='shoes'),
    path('store-info/', views.store_info_view, name='store_info'),
    path('contact/', views.contact_view, name='contact'),
    path('health/', views.health_check_view, name='health'),
]
