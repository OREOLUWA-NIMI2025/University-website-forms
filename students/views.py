from django.shortcuts import render, redirect
from students.models import Student
from .forms import StudentForm

def list_students(request):
    all_students= Student.objects.all()
    return render(request, "students/new_template.html", {"all_students":all_students})
    # return render(request, "students/student.html", {"all_students":all_students})


def retrieve_student(request, id_from_the_web):
    single_student= Student.objects.get(id=id_from_the_web)
    return render(request, "students/one.html", {"single_student": single_student})


def create_student(request):
    if request.method == "GET":
        form=StudentForm()
    else:
        form = StudentForm(request.POST, request.F)
        if form.is_valid():
         form.save()
        return redirect("create_students")
    return render(request, "students/student_form.html",{"form":form})