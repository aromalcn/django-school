from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
 context = {
 "user":"vinayak",
 "student":{"name":"vinayak"},
 "items":["rubber","pen","note"],
 }
 return render(request, 'students/home.html', context)
def about(request):
    return render(request, 'students/about.html')   
def contact(request):
    return HttpResponse("you can contact us at 90229812101")