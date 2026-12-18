from django.shortcuts import render
from django.http import HttpResponse
from .forms import ContactForm
# Create your views here.
def home(request):
    # return HttpResponse("hi  my name is santhosh g p !...")
    return render(request,'home/index.html')
def index(request):
    name='santhosh'
    age=22
    job='software developer'
    marks = 85
    skills = ["Python", "Django", "HTML", "CSS", "SQL"]
    data={
        'name':name,
        'age':age,
        'job':job, 'marks': marks,
        'skills':skills
    }
    return render(request,'home/index1.html',data)
def contact(request):

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            age=form.cleaned_data['age']

            print(name)
            print(email)
            print(message)
            print(age)

    else:

        form = ContactForm()

    return render(
        request,
        'home/Contact.html',
        {'form': form}
    )
