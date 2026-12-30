import logging

from django.shortcuts import render
from django.views.decorators.http import require_safe

from .forms import TripSearchForm
from .models import Station
from .route_search import RouteSearchUnavailable, find_routes

logger = logging.getLogger(__name__)


@require_safe
def home(request):
    return _show_page(request, TripSearchForm())


@require_safe
def search(request):
    form = TripSearchForm(request.GET)
    if not form.is_valid():
        return _show_page(request, form)

    try:
        routes = find_routes(
            form.cleaned_data["destination"], form.cleaned_data["date"]
        )
    except RouteSearchUnavailable:
        return _show_page(request, form, state="unavailable")
    except Exception:
        # The destination and date are left out to protect privacy (N07).
        logger.exception("Route search failed")
        return _show_page(request, form, state="failed", status=500)
    return _show_page(request, form, state="results" if routes else "none")


def _show_page(request, form, state=None, status=200):
    context = {
        "form": form,
        "has_destinations": Station.objects.destinations().exists(),
        "state": state,
    }
    return render(request, "trips/search.html", context, status=status)
