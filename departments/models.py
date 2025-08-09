from django.db import models

from faculty.models import Faculty


class Department(models.Model):
    name = models.CharField(max_length=100)
    faculty = models.ForeignKey(Faculty, max_length=100 , on_delete=models.CASCADE, related_name= "departments")

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural= "Department"

#6 applications for a school system base project
# thank you for your time love you all 