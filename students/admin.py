from django.contrib import admin
from students.models import Student, Enrollment
# Register your models here.
# admin.site.register(Doctor)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    search_fields = ["first_name","last_name"]
    list_display = ["first_name","last_name","email"]
    list_filter = ("phone_number",)
admin.site.site_header = "JSchol Admin Panel"
admin.site.site_title = "JSchool Dashboard"
admin.site.index_title = "Welcome to Admin Portal"


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    search_fields = ["course"]
    list_display = ["course","enrollment_date"]
    list_filter = ("enrollment_date",)

admin.site.site_header = "JSchol Admin Panel"
admin.site.site_title = "JSchool Dashboard"
admin.site.index_title = "Welcome to Admin Portal"

