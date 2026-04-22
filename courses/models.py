from django.db import models
from instructors.models import Instructor


# Base model (no id here since we want custom names)
class BaseModel(models.Model):

    class Meta:
        abstract = True


# Course Table
class Course(BaseModel):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=200)
    course_description = models.TextField()


# Assignment Table
class Assignment(BaseModel):
    assignment_id = models.AutoField(primary_key=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE)
    assignment_name = models.CharField(max_length=200)
    due_date = models.DateField()