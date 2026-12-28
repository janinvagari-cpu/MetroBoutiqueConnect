from django.urls import path

from . import views

app_name = 'categories'

urlpatterns = [
    path('', views.category_list_view, name='list'),
    path('manage/', views.category_manage_view, name='manage'),
    path('create/', views.category_create_view, name='create'),
    path('<slug:slug>/edit/', views.category_edit_view, name='edit'),
    path('<slug:slug>/', views.category_detail_view, name='detail'),
]
