from django.urls import path
from .views import create_student, get_students, update_student, delete_student



urlpatterns = [
    path("create/", create_student),
    path("students/", get_students),
    path("update/<int:pk>/", update_student),
    path("delete/<int:pk>/", delete_student),
   
]