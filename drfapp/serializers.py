from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Car


User = get_user_model()


class CarSerializer(serializers.ModelSerializer):
    # автор в JSON - это имя пользователя (username), а не его id;
    # при записи по username находится нужный пользователь
    author = serializers.SlugRelatedField(
        slug_field='username', queryset=User.objects.all()
    )
    # write_only: поле принимается при записи, но в ответах не показывается
    brand = serializers.CharField(write_only=True, max_length=100)

    class Meta:
        model = Car
        fields = (
            'model_name',
            'horsepower',
            'author',
            'brand',
        )
