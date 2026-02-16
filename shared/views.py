
from django.shortcuts import render

def first_page(request):
    return render(request,'index.html')

def test(request):
    return render(request,'index1.html')
