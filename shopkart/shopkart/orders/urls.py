from django.urls import path
from . import views
urlpatterns = [
    path("", views.history, name="orders"),
    path("checkout/", views.checkout, name="checkout"),
    path("<int:pk>/", views.detail, name="order"),
]
