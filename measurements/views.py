from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework import status
from .models import Sensor, Measurement
from .serializers import (
    SensorSerializer, SensorDetailSerializer,
    MeasurementSerializer, MeasurementCreateSerializer
)


class SensorViewSet(ModelViewSet):
    """ViewSet для датчиков."""
    queryset = Sensor.objects.all()

    def get_serializer_class(self):
        """Выбор сериализатора в зависимости от действия."""
        if self.action == 'retrieve':
            return SensorDetailSerializer
        return SensorSerializer

    def create(self, request, *args, **kwargs):
        """Создание нового датчика."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        """Обновление датчика."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)


class MeasurementCreateView(CreateAPIView):
    """Вьюха для создания измерений."""
    queryset = Measurement.objects.all()
    serializer_class = MeasurementCreateSerializer