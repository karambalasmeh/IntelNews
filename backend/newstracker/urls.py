from django.urls import path
from . import views

app_name = 'newstracker'

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
]