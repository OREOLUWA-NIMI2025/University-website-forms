from django import forms
from departments.models import Department



class DepartmentalForm(forms.ModelForm):
    class Meta:
        model = Department
        field = "__all__"







