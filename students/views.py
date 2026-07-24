from django.http import HttpResponse

def student(request):
    return HttpResponse("<h1>Raghu Namaste!</h1>")