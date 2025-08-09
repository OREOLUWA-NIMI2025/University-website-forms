from django.db import models

SEMESTER_CHOICE=(
    ("1st", "first semester"),
    ("2nd", "second semester")
)


LEVEL_CHOICES = (
    ("100", "100 Level"),
    ("200", "200 Level"),
    ("300", "300 Level"),
    ("400", "400 Level"),
    ("500", "Final Year"),
)
# Create your models here.
class Course(models.Model):
    code = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=150)
    department=models.ForeignKey("departments.Department", on_delete=models.CASCADE)
    level = models.CharField(choices=LEVEL_CHOICES, max_length=20)
    semester = models.CharField(choices=SEMESTER_CHOICE, max_length=20)

    def __str__(self):
      return f"{self.code} - {self.title}"

