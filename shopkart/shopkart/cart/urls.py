from django.urls import path
from . import views
urlpatterns = [
    path("", views.view_cart, name="cart"),
    path("add/<int:pk>/", views.add, name="cart_add"),
    path("update/<int:pk>/", views.update, name="cart_update"),
]
