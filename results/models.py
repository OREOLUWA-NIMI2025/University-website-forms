from django.db import models

# Create your models here.
class Result(models.Model):
    student = models.ForeignKey("students.Student", on_delete=models.CASCADE)
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    

    def __str__(self):
      return f"{self.student} - {self.course}"
  
  

  
  