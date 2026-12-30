"""Finds routes. Knows nothing about pages or HTML."""


class RouteSearchUnavailable(Exception):
    """Route finding has not been built yet."""


def find_routes(destination, travel_date):
    """Return the routes from Bangalore to a station on a date.

    F03 (direct trains) and F04 (one-change routes) will replace this.
    """
    raise RouteSearchUnavailable
