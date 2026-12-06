from django.urls import path
from . import views

urlpatterns = [
    path("accounts/login/", views.PortfolioLoginView.as_view(), name="login"),
    path("accounts/register/", views.register, name="register"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("", views.home, name="home"),
    path("digital-clock/", views.digital_clock, name="digital_clock"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
]
