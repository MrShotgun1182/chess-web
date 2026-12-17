from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_safe

from landing import actions as landing_actions


@require_safe
def HomeView(request: HttpRequest) -> HttpResponse:
    courses = landing_actions.GetCoursesAction()
    return render(request, "landing/home.html", {"courses": courses})
