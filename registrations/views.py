from django.shortcuts import redirect, render
from .forms import CourseRegistrationForm
from .models import CourseRegistration
# Create your views here.

def list_course(request):
    list=CourseRegistration.objects.all()
    return render(request, "all/all_course.html", {'list': list})