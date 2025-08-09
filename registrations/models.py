from django.db import models

# Create your models here.
class CourseRegistration(models.Model):
    student = models.ForeignKey("students.Student", on_delete=models.CASCADE)
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE)
    date_registered = models.DateTimeField(auto_now_add=True)


    class Meta:
        unique_together = ("student", "course")

    def __str__(self):
       return f"{self.student} registered for {self.course}"

