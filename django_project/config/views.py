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


# Demonstration review data. Replace this fixture with the project's Dealer/Review
# database models when those models are available.
DEMO_DEALER_REVIEWS = {
    1: [
        {
            "review_id": 1,
            "dealer_id": 1,
            "reviewer": "Alex",
            "rating": 5,
            "comment": "Helpful staff and a smooth buying experience.",
        },
        {
            "review_id": 2,
            "dealer_id": 1,
            "reviewer": "Jamie",
            "rating": 4,
            "comment": "Good service and clear communication.",
        },
    ],
}


def get_dealer_reviews(request, dealer_id):
    if request.method != "GET":
        return JsonResponse({"detail": "Use GET to retrieve dealer reviews."}, status=405)

    reviews = DEMO_DEALER_REVIEWS.get(dealer_id, [])
    return JsonResponse({
        "dealer_id": dealer_id,
        "count": len(reviews),
        "reviews": reviews,
    }, status=200)


# Demonstration dealer data. Replace this fixture with Dealer.objects.all()
# once the application's Dealer database model is added.
DEMO_DEALERS = [
    {
        "dealer_id": 1,
        "name": "Demo Auto Dealer",
        "city": "Topeka",
        "state": "Kansas",
        "country": "USA",
    },
]


def get_all_dealers(request):
    if request.method != "GET":
        return JsonResponse({"detail": "Use GET to retrieve dealers."}, status=405)

    return JsonResponse({
        "count": len(DEMO_DEALERS),
        "dealers": DEMO_DEALERS,
    }, status=200)


def get_dealer_by_id(request, dealer_id):
    if request.method != "GET":
        return JsonResponse({"detail": "Use GET to retrieve dealer details."}, status=405)

    dealer = next(
        (item for item in DEMO_DEALERS if item["dealer_id"] == dealer_id),
        None,
    )
    if dealer is None:
        return JsonResponse(
            {"detail": "Dealer not found.", "dealer_id": dealer_id},
            status=404,
        )

    return JsonResponse(dealer, status=200)


def get_dealers_by_state(request, state):
    if request.method != "GET":
        return JsonResponse({"detail": "Use GET to retrieve dealers by state."}, status=405)

    matching_dealers = [
        dealer for dealer in DEMO_DEALERS
        if dealer.get("state", "").casefold() == state.casefold()
    ]
    return JsonResponse({
        "state": state,
        "count": len(matching_dealers),
        "dealers": matching_dealers,
    }, status=200)


# Demonstration car make/model data for the get-all-car-makes task.
# Replace this fixture with the project's database/API data when available.
DEMO_CAR_MAKES = [
    {"id": 1, "name": "Toyota", "models": ["Camry", "Corolla", "Prius", "RAV4"]},
    {"id": 2, "name": "Honda", "models": ["Accord", "Civic", "CR-V", "Pilot"]},
    {"id": 3, "name": "Ford", "models": ["F-150", "Escape", "Explorer", "Mustang"]},
    {"id": 4, "name": "BMW", "models": ["3 Series", "5 Series", "X3", "X5"]},
]


def get_all_car_makes(request):
    if request.method != "GET":
        return JsonResponse({"detail": "Use GET to retrieve car makes and models."}, status=405)

    return JsonResponse({
        "count": len(DEMO_CAR_MAKES),
        "car_makes": DEMO_CAR_MAKES,
    }, status=200)


# Lightweight demonstration sentiment endpoint for a submitted review.
# This keyword-based example is not a trained machine-learning model.
POSITIVE_REVIEW_WORDS = {
    "amazing", "excellent", "fantastic", "good", "great", "helpful",
    "love", "outstanding", "pleasant", "wonderful",
}
NEGATIVE_REVIEW_WORDS = {
    "awful", "bad", "disappointing", "hate", "horrible", "poor",
    "terrible", "unhelpful", "worst",
}


@csrf_exempt
def analyze_review(request):
    if request.method != "POST":
        return JsonResponse({"detail": "Use POST with review_text."}, status=405)

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"detail": "Request body must be valid JSON."}, status=400)

    review_text = payload.get("review_text", "")
    if not isinstance(review_text, str) or not review_text.strip():
        return JsonResponse({"detail": "review_text must be a non-empty string."}, status=400)

    words = {
        word.strip(".,!?;:()[]{}\"'").casefold()
        for word in review_text.split()
    }
    positive_hits = len(words & POSITIVE_REVIEW_WORDS)
    negative_hits = len(words & NEGATIVE_REVIEW_WORDS)

    if positive_hits > negative_hits:
        sentiment = "positive"
    elif negative_hits > positive_hits:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return JsonResponse({
        "review_text": review_text,
        "sentiment": sentiment,
    }, status=200)
