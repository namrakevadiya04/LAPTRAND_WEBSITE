from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('predict/', views.predict_price, name='predict_price'),
    path('about/', views.about, name='about'),
] 