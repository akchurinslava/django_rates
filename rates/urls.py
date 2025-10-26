from django.urls import path
from . import views


app_name = 'rates'
urlpatterns = [
    path('', views.index, name='index'),
    path('<int:rate_id>', views.single_rate, name='single_rate')
]