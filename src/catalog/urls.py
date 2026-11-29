from django.urls import path
from . import views
from .api_views import MaterialListAPIView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.material_list, name="material_list"),
    path("api/materials/", MaterialListAPIView.as_view(), name="api_materials"),
    path("register/", views.SignUpView.as_view(), name="register"),
]
