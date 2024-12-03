from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser, Organization

# Register your models here.
admin.site.register(Organization)


# admin.site.register(CustomUser)
class MyUserAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email')
    list_filter = ('is_active', 'is_staff', 'is_superuser')
    search_fields = ('first_name', 'last_name', 'email', 'phone')

    fieldsets = (
        ('User Info',
         {'fields': ('username', 'email', 'first_name', 'last_name', 'phone', 'password')}),
        ('Permissions', {
            'fields': ('is_staff', 'is_active', 'is_superuser'), }),
        ('Organization', {'fields': ('organization', 'role', 'groups', 'user_permissions')}),
        ('Personal', {'fields': ('date_joined', 'last_login')}),
    )


admin.site.register(CustomUser, MyUserAdmin)
