from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # все адреса приложения (api/cars/) подключаются из drfapp/urls.py
    path("", include("drfapp.urls")),
]
