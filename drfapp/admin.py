from django.contrib import admin

from .models import Car

# чтобы автомобили можно было смотреть и править в админке /admin/
admin.site.register(Car)
