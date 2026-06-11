from django.shortcuts import render ,redirect
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate,login
from .models import Note

# Create your views here.
def home(request):
    notes = Note.objects.filter(username=request.user.username)

    return render(request, 'index.html', {'notes': notes})

def register_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('password')
        User.objects.create_user(username=a,password=b)
        return redirect('login_page')
    return render(request,'register.html')


def login_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('password')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('home')
        else:
            return redirect('register_page')

    return render(request,'login.html')

def create_page(request):
    if request.method == 'POST':
        content = request.POST.get('create')

        Note.objects.create(username=request.user.username,content=content)

        return redirect('home')

    return render(request, 'create.html')

def edit_page(request, id):

    note = Note.objects.get(id=id)

    if request.method == 'POST':
        note.content = request.POST.get('edit')
        note.save()
        return redirect('home')

    return render(request, 'edit.html', {'note': note})

def delete_page(request, id):

    note = Note.objects.get(id=id)
    note.delete()
    return redirect('home')