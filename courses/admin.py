from django.contrib import admin
from .models import Course, Assignment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    search_fields = ["course_name", "course_description"]
    list_display = ["course_id", "course_name", "course_description"]
    list_filter = ("course_name",)
    ordering = ["course_id"] 

admin.site.site_header = "JSchool Admin Panel"
admin.site.site_title = "JSchool Dashboard"
admin.site.index_title = "Welcome to Admin Portal"

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    search_fields = ["assignment_name", "due_date"]
    list_display = ["assignment_id", "course", "instructor", "assignment_name", "due_date"]
    list_filter = ("assignment_name",)
    ordering = ["assignment_id"] 

admin.site.site_header = "JSchool Admin Panel"
admin.site.site_title = "JSchool Dashboard"
admin.site.index_title = "Welcome to Admin Portal"



