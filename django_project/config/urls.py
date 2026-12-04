from django.contrib import admin
from django.urls import path
from .views import home, login_user, logout_user, get_dealer_reviews, get_all_dealers, get_dealer_by_id, get_dealers_by_state, get_all_car_makes, analyze_review

urlpatterns = [
    path("", home, name="home"),
    path("login/", login_user, name="login"),
    path("logout/", logout_user, name="logout"),
    path("dealer/<int:dealer_id>/reviews/", get_dealer_reviews, name="dealer-reviews"),
    path("dealers/", get_all_dealers, name="all-dealers"),
    path("dealers/<int:dealer_id>/", get_dealer_by_id, name="dealer-by-id"),
    path("dealers/state/<str:state>/", get_dealers_by_state, name="dealers-by-state"),
    path("car-makes/", get_all_car_makes, name="all-car-makes"),
    path("analyze-review/", analyze_review, name="analyze-review"),
    path("admin/", admin.site.urls),
]
