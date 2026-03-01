from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello world!!!")

def home2(request):
    return HttpResponse("Hello from other side!!!")
