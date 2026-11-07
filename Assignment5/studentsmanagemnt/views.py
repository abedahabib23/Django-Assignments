from django.shortcuts import redirect, render

from .forms import StudentForm
from .models import Student

def add_student(request):
    form = StudentForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        name = form.cleaned_data['name']
        university_id = form.cleaned_data['university_id']
        national_id = form.cleaned_data['national_id']
        mobile = form.cleaned_data['mobile']
        address = form.cleaned_data['address']
        date_of_birth = form.cleaned_data['date_of_birth']
        image = form.cleaned_data['image']
        
        if not name.replace(' ','').isalpha():
            form.add_error('name', 'Name should contain only letters   No numbers or symbols. .')

        if len(str(university_id)) != 9:
            form.add_error('university_id', 'University ID should be 9 digits.')
        elif not str(university_id).startswith(('1','2')):
            form.add_error('university_id', 'University ID should start with 1 or 2.')

        if len(str(national_id)) != 9:
            form.add_error('national_id', 'National ID should be 9 digits.')
        elif not str(national_id).startswith(('9','8','4')):
            form.add_error('national_id', 'National ID should start with 9, 8, or 4.')

        if not mobile.isdigit():
            form.add_error('mobile', 'Mobile number should contain only digits.')
        elif not mobile.startswith(('059','056')):
            form.add_error('mobile', 'Mobile number should start with 059 or 056.')

        if  not image.name.lower().endswith(('.jpg', '.png')):
            form.add_error('image', 'Image should be in JPG, or PNG format.')

        if not form.errors:
            form.save()
            return redirect('index')    

    return render(request,'students/register.html',{'form':form})

def index(request):
    students = Student.objects.all()

    return render(request,'students/index.html',{'students':students})