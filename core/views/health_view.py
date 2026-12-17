from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_safe


@require_safe
def HealthView(request: HttpRequest) -> JsonResponse:
    """Process liveness only. No database or domain dependencies."""
    return JsonResponse({"status": "ok"})
