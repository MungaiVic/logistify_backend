from django.urls import path

from authapp import views

urlpatterns = [
    path('login/user/', views.UserLogin.as_view(), name='signin'),
]
