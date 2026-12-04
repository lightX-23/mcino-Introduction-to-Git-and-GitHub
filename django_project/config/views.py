import json

from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt


def home(request):
    return HttpResponse("<h1>Django server is running!</h1><p>Simple Django demo project.</p>")


@csrf_exempt
def login_user(request):
    if request.method != "POST":
        return JsonResponse({"detail": "Use POST with username and password."}, status=405)

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"detail": "Request body must be valid JSON."}, status=400)

    username = payload.get("username", "")
    password = payload.get("password", "")
    user = authenticate(request, username=username, password=password)

    if user is None:
        return JsonResponse({"detail": "Invalid username or password."}, status=401)

    login(request, user)
    return JsonResponse({
        "detail": "Login successful.",
        "username": user.get_username(),
    }, status=200)



@csrf_exempt
def logout_user(request):
    if request.method != "POST":
        return JsonResponse({"detail": "Use POST to log out."}, status=405)

    if not request.user.is_authenticated:
        return JsonResponse({"detail": "No authenticated user session."}, status=401)

    logout(request)
    return JsonResponse({"detail": "Logout successful."}, status=200)
