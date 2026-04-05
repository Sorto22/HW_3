from rest_framework import serializers
from .models import Sensor, Measurement


class MeasurementSerializer(serializers.ModelSerializer):
    """Сериализатор для измерений."""

    class Meta:
        model = Measurement
        fields = ['id', 'temperature', 'created_at', 'image']
        read_only_fields = ['created_at']


class SensorSerializer(serializers.ModelSerializer):
    """Сериализатор для датчиков (краткая информация)."""

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']


class SensorDetailSerializer(serializers.ModelSerializer):
    """Сериализатор для детальной информации о датчике с измерениями."""
    measurements = MeasurementSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']


class MeasurementCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания измерений."""

    class Meta:
        model = Measurement
        fields = ['sensor', 'temperature', 'image']