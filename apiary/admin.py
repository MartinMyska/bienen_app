from django.contrib import admin

from .models import (
    Apiary,
    ApiaryForage,
    ApiaryInvitation,
    ApiaryMembership,
    ApiaryNote,
    FloraObservation,
    ForageSource,
)

admin.site.register(Apiary)
admin.site.register(ApiaryMembership)
admin.site.register(ApiaryInvitation)
admin.site.register(ApiaryNote)
admin.site.register(ForageSource)
admin.site.register(ApiaryForage)
admin.site.register(FloraObservation)
