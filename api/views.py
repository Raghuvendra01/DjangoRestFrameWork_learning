from django.shortcuts import render
from django.http import JsonResponse

def studentsViewApi(request):
    students={
        'id':1,
        'name': "raghu",
        'class': "Bachelor of Technology",
    }
    return JsonResponse(students)
