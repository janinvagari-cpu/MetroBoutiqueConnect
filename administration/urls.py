from django.urls import path

from . import views

app_name = 'administration'

urlpatterns = [
    path('', views.administration_dashboard_view, name='dashboard'),
    path('inquiries/', views.inquiry_list_view, name='inquiries'),
]
