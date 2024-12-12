from django.urls import path

from authapp import views

urlpatterns = [
    path('login/user/', views.UserLogin.as_view(), name='signin'),
    path('logout/user/', views.UserLogout.as_view(), name='signout'),
    path('verify-token', views.verify_token),
]
