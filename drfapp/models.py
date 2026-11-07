from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Car(models.Model):
    brand = models.CharField(max_length=100)  # марка, например Toyota
    model_name = models.CharField(max_length=100)  # модель, например Camry
    horsepower = models.PositiveIntegerField()  # мощность, л.с. (не может быть отрицательной)
    # кто добавил запись; related_name позволяет получить машины пользователя: user.cars.all()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars')

    def __str__(self) -> str:
        return f"{self.model_name} ({self.brand})"
