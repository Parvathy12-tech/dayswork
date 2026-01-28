from django.shortcuts import render

def home(request):
    return render(request, 'works/home.html')

def about(request):
    return render(request, 'works/about.html')