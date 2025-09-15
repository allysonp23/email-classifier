from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('email-classifier/', views.gemini_chat, name='email_classifier'),
]
