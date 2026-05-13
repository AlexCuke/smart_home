from django.db import models


class Sensor(models.Model):
    """Датчик: название и описание."""
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.CharField(
        max_length=255, 
        blank=True, 
        null=True, 
        verbose_name='Описание'
    )

    def __str__(self):
        return self.name


class Measurement(models.Model):
    """Измерение температуры: ссылка на датчик, температура и время."""
    sensor = models.ForeignKey(
        Sensor, 
        on_delete=models.CASCADE, 
        related_name='measurements',
        verbose_name='ID датчика'
    )
    temperature = models.FloatField(verbose_name='Температура')
    created_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name='Дата и время измерения'
    )

    def __str__(self):
        return f"{self.sensor.name}: {self.temperature} ({self.created_at})"