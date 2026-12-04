from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Django server is running!</h1><p>Simple Django demo project.</p>")
