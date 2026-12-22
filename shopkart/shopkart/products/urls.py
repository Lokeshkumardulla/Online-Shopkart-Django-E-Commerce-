from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.product_list, name="products"),
    path("products/<int:pk>/", views.detail, name="detail"),
    path("products/<int:pk>/review/", views.review, name="review"),
]
