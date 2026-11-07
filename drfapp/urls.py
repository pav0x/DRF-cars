from django.urls import path

from .views import GetCarInfoView


urlpatterns = [
    path('api/cars/', GetCarInfoView.as_view()),
]
