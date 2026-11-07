from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Car
from .serializers import CarSerializer


class GetCarInfoView(APIView):
    serializer_class = CarSerializer

    def get(self, request):
        """Чтение: вернуть список всех автомобилей."""
        queryset = Car.objects.all()
        serializer_for_queryset = self.serializer_class(instance=queryset, many=True)
        return Response(serializer_for_queryset.data)

    def post(self, request):
        """Запись: проверить присланные данные и сохранить новый автомобиль."""
        serializer_for_writing = self.serializer_class(data=request.data)
        # при ошибке в данных DRF сам вернёт ответ 400 с описанием проблем
        serializer_for_writing.is_valid(raise_exception=True)
        serializer_for_writing.save()
        return Response(serializer_for_writing.data, status=status.HTTP_201_CREATED)
