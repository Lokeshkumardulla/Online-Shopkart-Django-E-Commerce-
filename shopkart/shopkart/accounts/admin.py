from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Address, User, UserProfile
admin.site.register(User, UserAdmin)
admin.site.register([UserProfile, Address])
