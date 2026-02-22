from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Department, Asset


admin.site.register(Department)
admin.site.register(Asset)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Extra Info", {"fields": ("employee_id", "department")}),
    )

    list_display = ("username", "email", "employee_id", "department", "is_staff")
    
    