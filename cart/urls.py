from django.urls import path

from . import views

app_name = 'cart'

urlpatterns = [
    path('', views.cart_index_view, name='index'),
]
