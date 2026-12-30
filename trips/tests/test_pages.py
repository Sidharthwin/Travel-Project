from datetime import date
from unittest.mock import patch

from django.db import DatabaseError
from django.test import TestCase

from trips.models import Station

SEARCH = {"destination": "RMM", "date": "2999-01-01"}


class PageTests(TestCase):
    fixtures = ["sample_stations"]

    def search(self, **changes):
        return self.client.get("/search/", {**SEARCH, **changes})

    def test_home_shows_form_without_errors(self):
        response = self.client.get("/")
        self.assertContains(response, "Find another way from Bangalore")
        self.assertNotContains(response, "Choose a destination.")

    @patch("trips.views.find_routes", return_value=[])
    def test_valid_search_runs_once_with_its_values(self, find_routes):
        response = self.search()
        find_routes.assert_called_once_with(
            Station.objects.get(code="RMM"), date(2999, 1, 1)
        )
        self.assertContains(response, "No route found. Try another date.")

    @patch("trips.views.find_routes", return_value=["a route"])
    def test_found_routes_show_results_area(self, _find):
        response = self.search()
        self.assertContains(response, "<h2>Routes</h2>", html=True)
        self.assertNotContains(response, "No route found")

    @patch("trips.views.find_routes")
    def test_invalid_search_keeps_input_and_does_not_run(self, find_routes):
        response = self.search(date="2020-01-01")
        find_routes.assert_not_called()
        self.assertContains(response, "Choose today or a later date.")
        self.assertContains(
            response, '<option value="RMM" selected>Rameswaram</option>', html=True
        )
        self.assertContains(response, 'value="2020-01-01"')
        self.assertContains(response, 'aria-describedby="id_date_error"')
        self.assertContains(response, 'id="id_date_error"')

    def test_search_without_values_shows_both_errors(self):
        response = self.client.get("/search/")
        self.assertContains(response, "Choose a destination.")
        self.assertContains(response, "Enter a travel date.")

    def test_unbuilt_search_is_honest(self):
        response = self.search()
        self.assertContains(response, "Route search isn't available yet.")
        self.assertNotContains(response, "No route found")

    @patch(
        "trips.views.find_routes",
        side_effect=RuntimeError("no path to RMM on 2999-01-01"),
    )
    def test_failed_search_offers_retry_and_logs_no_search_details(self, _find):
        with self.assertLogs("trips", "ERROR") as logs:
            response = self.search()
        self.assertContains(
            response, "Something went wrong with the search.", status_code=500
        )
        self.assertContains(response, "Try again", status_code=500)
        for name, value in SEARCH.items():
            self.assertContains(
                response,
                f'<input type="hidden" name="{name}" value="{value}">',
                status_code=500,
                html=True,
            )
        self.assertIn("RuntimeError", logs.output[0])
        self.assertNotIn("RMM", logs.output[0])
        self.assertNotIn("2999", logs.output[0])

    def test_no_stations(self):
        Station.objects.all().delete()
        for address in ("/", "/search/"):
            with self.subTest(address=address):
                response = self.client.get(address)
                self.assertContains(response, "No destinations are available yet.")
                self.assertNotContains(response, "<button")

    def test_html_in_address_is_escaped(self):
        response = self.search(date='"><script>alert(1)</script>')
        self.assertNotContains(response, "<script>alert(1)")

    @patch("trips.views.Station.objects.destinations", side_effect=DatabaseError)
    def test_other_failures_show_plain_error_page(self, _destinations):
        self.client.raise_request_exception = False
        response = self.client.get("/")
        self.assertContains(
            response, "Something went wrong. Please try again later.", status_code=500
        )
