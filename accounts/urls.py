from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.StoreLoginView.as_view(), name='login'),
    path('logout/', views.StoreLogoutView.as_view(), name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('roles/', views.roles_overview_view, name='roles'),
]
