from django import forms
from courses.models import Course


class CourseRegistrationForm(forms.ModelForm):
    class Meta:
        model=Course
        field = "__all__"
