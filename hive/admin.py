from django.contrib import admin

from .models import Hive, HiveEvent, HiveLocation, HiveWeight, Queen, QueenRearing

admin.site.register(Hive)
admin.site.register(HiveLocation)
admin.site.register(HiveEvent)
admin.site.register(HiveWeight)
admin.site.register(QueenRearing)
admin.site.register(Queen)
