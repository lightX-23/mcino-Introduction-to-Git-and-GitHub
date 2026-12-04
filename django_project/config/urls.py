from django.contrib import admin
from django.urls import path
from .views import home, login_user, logout_user, get_dealer_reviews, get_all_dealers

urlpatterns = [
    path("", home, name="home"),
    path("login/", login_user, name="login"),
    path("logout/", logout_user, name="logout"),
    path("dealer/<int:dealer_id>/reviews/", get_dealer_reviews, name="dealer-reviews"),
    path("dealers/", get_all_dealers, name="all-dealers"),
    path("admin/", admin.site.urls),
]
