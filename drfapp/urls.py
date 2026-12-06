from django.urls import path
from django.views.generic import TemplateView

from .views import GetCarInfoView


urlpatterns = [
    path("api/cars/", GetCarInfoView.as_view()),
    path("", TemplateView.as_view(
        template_name="cars/app.html", extra_context={"page": "catalog"},
    ), name="cars-catalog"),
    path("cars/add/", TemplateView.as_view(
        template_name="cars/app.html", extra_context={"page": "add"},
    ), name="cars-add"),
]
