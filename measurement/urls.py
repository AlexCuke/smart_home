from django.urls import path
from .views import SensorView, SensorDetailView, MeasurementView, api_index

urlpatterns = [
    path('', api_index),                             # Главная: http://127.0.0.1:8000/
    path('sensors/', SensorView.as_view()),          # Датчики: http://127.0.0.1:8000/sensors/
    path('sensors/<pk>/', SensorDetailView.as_view()), # Один:   http://127.0.0.1:8000/sensors/1/
    path('measurements/', MeasurementView.as_view()), # Темп:    http://127.0.0.1:8000/measurements/
]