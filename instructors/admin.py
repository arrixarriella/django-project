from django.contrib import admin
from instructors.models import Instructor

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    search_fields = ["first_name", "last_name"]
    list_display = ["first_name", "last_name", "email"]
    list_filter = ("email",)
