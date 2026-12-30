from datetime import UTC, date, datetime
from unittest.mock import patch

from django.test import TestCase

from trips.forms import TripSearchForm

# 00:01 on 10 January in India, while it is still 9 January in UTC.
NOW = datetime(2027, 1, 9, 18, 31, tzinfo=UTC)


@patch("django.utils.timezone.now", return_value=NOW)
class TripSearchFormTests(TestCase):
    fixtures = ["sample_stations"]

    def test_valid_search(self, _now):
        form = TripSearchForm({"destination": "RMM", "date": "2027-01-10"})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["destination"].code, "RMM")
        self.assertEqual(form.cleaned_data["date"], date(2027, 1, 10))

    def test_problems_show_their_message(self, _now):
        cases = [
            ("destination", "", "Choose a destination."),
            ("destination", "XXX", "Choose a destination from the list."),
            ("destination", "SBC", "Choose a destination other than Bangalore."),
            ("date", "", "Enter a travel date."),
            ("date", "tomorrow", "Enter a valid date."),
            ("date", "2027-02-30", "Enter a valid date."),
            ("date", "2027-01-09", "Choose today or a later date."),
        ]
        for field, value, message in cases:
            with self.subTest(field=field, value=value):
                data = {"destination": "RMM", "date": "2027-01-10", field: value}
                self.assertEqual(TripSearchForm(data).errors, {field: [message]})

    def test_dropdown_leaves_out_bangalore(self, _now):
        html = str(TripSearchForm()["destination"])
        self.assertIn("Choose a station", html)
        self.assertIn("Rameswaram", html)
        self.assertNotIn("KSR Bengaluru", html)
