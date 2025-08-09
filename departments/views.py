from django.shortcuts import render, redirect
from .forms import DepartmentalForm
# Create your views here.



def departmental_registration(request):
    if request.method == "GET":
        department_form = DepartmentalForm()
    else:
        department_form = DepartmentalForm(request.POST, request.FILES)
        if department_form.is_valid():
            department_form.save()
        return redirect("list-course")
    return render(request, "course/create_course.html", {'departmentForm':department_form})
