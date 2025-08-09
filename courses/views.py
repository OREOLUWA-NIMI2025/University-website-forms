from django.shortcuts import render, redirect
from .models import Course
from django.shortcuts import redirect, render
# from .forms import CourseRegistrationForm
# 


def list_courses(request):
    list_courses= Course.objects.get()
    return render(request, "course/course.html", {"list_courses": list_courses})

def delete_course(request, id_from_the_web):
    delete_course = Course.objects.get(id=id_from_the_web)
    delete_course.delete()
    return redirect("course has been remove succesfully")


