from django.contrib import admin

from .models import profil, Leads, User

# Register your models here.
#admin.site.register(profil)
admin.site.register(User)
admin.site.register(Leads)