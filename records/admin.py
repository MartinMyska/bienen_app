from django.contrib import admin

from .models import Feeding, Harvest, Inspection, Photo, Task, Treatment, VarroaCount

admin.site.register(Inspection)
admin.site.register(VarroaCount)
admin.site.register(Harvest)
admin.site.register(Treatment)
admin.site.register(Feeding)
admin.site.register(Task)
admin.site.register(Photo)
