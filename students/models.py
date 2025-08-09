from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


UNDERGRADUATE_LEVEL=(
    ("part_1", "100 level"),
    ("part_2", "200 level"),
    ("part_3", "300 level"),
    ("part_4", "400 level"),
    ("part_5", "final year")
)

def validate_image_size(value):
    # 1MB = 1024 * 1024 byte 
    max_size = 1024 * 1024
    if value.size > max_size:
        raise ValidationError(f"the image size should not exceed {max_size} bytes(1MB)")


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    matric_no = models.CharField(max_length=20, unique=True)
    age = models.BigIntegerField()
    department = models.ForeignKey("departments.Department", on_delete=models.SET_NULL, null=True)
    grade = models.CharField(choices=UNDERGRADUATE_LEVEL, max_length=50)
    image = models.ImageField(default="student.jpg", upload_to="student_pictures", validators=[validate_image_size])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.matric_no})"
    
    class Meta:
      verbose_name_plural= "Student"

    