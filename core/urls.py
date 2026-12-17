from django.contrib import admin
from django.urls import path

from core import views as core_views

from landing import views as landing_views

urlpatterns = [
    path("", landing_views.HomeView, name="home"),
    path("admin/", admin.site.urls),
    path("health/", core_views.HealthView, name="health"),
]
