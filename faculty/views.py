from django.shortcuts import redirect, render
from faculty.forms import FacultyForm
from .models import Faculty
# Create your views here.
def list_faculty(request):
    all_faculty = Faculty.objects.all()
    return render(request, "faculty/faculty.html", {"all_faculty":all_faculty})

def retrieve_faculty(request, id_from_the_web):
    retrieve_faculty=Faculty.objects.get(id=id_from_the_web)
    return render(request,"one/retrieve_one.html", {"retrieve_faculty":retrieve_faculty})

def delete_faculty(request, id_from_the_web):
    delete_faculty = Faculty.objects.get(id=id_from_the_web)
    delete_faculty.delete()
    return redirect("REMOVED SUCCESFULLY")

def Faculty_Registration(request):
    if request.method == "GET":
        faculty_form = FacultyForm()
    else:
        faculty_form = FacultyForm(request.POST, request.FILES)
        if faculty_form.is_valid():
            faculty_form.save()
        return redirect ("list_faculty")
    return render(request, "faculty/faculty_form.html", {'faculty_form':faculty_form})