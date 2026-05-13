from django.http import HttpResponse
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from .models import Sensor, Measurement
from .serializers import SensorSerializer, SensorDetailSerializer, MeasurementSerializer

# Главная страница с кнопками
def api_index(request):
    return HttpResponse("""
        <h1>Умный дом: Управление</h1>
        <ul>
            <li><a href="/sensors/"><b>Датчики</b> (Список и создание)</a></li>
            <li><a href="/measurements/"><b>Измерения</b> (Добавить температуру)</a></li>
        </ul>
        <p>Для удаления или изменения датчика зайдите в "Датчики" и допишите ID в адресную строку, например: /sensors/1/</p>
    """)

class SensorView(ListCreateAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

class SensorDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorDetailSerializer

class MeasurementView(CreateAPIView):
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer