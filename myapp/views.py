from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def home(request):
    # template = loader.get_template('base.html')
    # return HttpResponse(template.render())
    return render(request, 'home.html')

def gallary(request):
    # template = loader.get_template('base.html')
    # return HttpResponse(template.render())
    return render(request, 'gallary.html')

def contact(request):
    # template = loader.get_template('base.html')
    # return HttpResponse(template.render())
    return render(request, 'contact.html')
