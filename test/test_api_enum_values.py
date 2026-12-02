# coding: utf-8

"""
Regression tests: enum values the Suger API returns must parse.

Hand-written (not generated). Each case is a value the API serves that an
earlier SDK release rejected with a pydantic ValidationError:
- TimeUnit QUARTER / WEEK on a commit dimension (issue #7)
- GcpPeriodDurationUnit QUARTERLY_PERIOD on a GCP private offer's fixed price (issue #8)
- WorkloadProduct.productType SAAS on GCP products (issue #6)
"""

import unittest

from suger_sdk_python.models.commit_dimension import CommitDimension
from suger_sdk_python.models.gcp_period_duration import GcpPeriodDuration
from suger_sdk_python.models.time_unit import TimeUnit
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
from suger_sdk_python.models.workload_offer import WorkloadOffer
from suger_sdk_python.models.workload_product import WorkloadProduct


def quarterly_commit() -> dict:
    return {
        "key": "commit",
        "name": "Quarterly commit",
        "rate": 0.01,
        "timeUnit": "QUARTER",
        "length": 1,
    }


class TestApiEnumValues(unittest.TestCase):
    def test_commit_dimension_accepts_every_time_unit(self) -> None:
        for unit in ("DAY", "WEEK", "MONTH", "QUARTER", "YEAR"):
            with self.subTest(unit=unit):
                dim = CommitDimension.from_dict({"key": "commit", "timeUnit": unit})
                self.assertEqual(dim.time_unit, TimeUnit(unit))

    def test_offer_with_quarterly_commit_parses(self) -> None:
        offer = WorkloadOffer.from_dict(
            {"id": "offer-1", "partner": "GCP", "info": {"commits": [quarterly_commit()]}}
        )
        self.assertEqual(offer.info.commits[0].time_unit, TimeUnit("QUARTER"))

    def test_entitlement_with_quarterly_commit_parses(self) -> None:
        entitlement = WorkloadEntitlement.from_dict(
            {"id": "ent-1", "partner": "GCP", "info": {"commits": [quarterly_commit()]}}
        )
        self.assertEqual(entitlement.info.commits[0].time_unit, TimeUnit("QUARTER"))

    def test_gcp_quarterly_period_parses(self) -> None:
        period = GcpPeriodDuration.from_dict({"count": 1, "unit": "QUARTERLY_PERIOD"})
        self.assertEqual(period.unit.value, "QUARTERLY_PERIOD")

    def test_gcp_offer_with_quarterly_fixed_price_parses(self) -> None:
        offer = WorkloadOffer.from_dict(
            {
                "id": "offer-2",
                "partner": "GCP",
                "info": {
                    "gcpPrivateOffer": {
                        "priceModel": {
                            "fixedPrice": {"period": {"count": 1, "unit": "QUARTERLY_PERIOD"}}
                        }
                    }
                },
            }
        )
        unit = offer.info.gcp_private_offer.price_model.fixed_price.period.unit
        self.assertEqual(unit.value, "QUARTERLY_PERIOD")

    def test_gcp_saas_product_type_parses(self) -> None:
        product = WorkloadProduct.from_dict({"id": "product-1", "productType": "SAAS"})
        self.assertEqual(product.product_type, "SAAS")


if __name__ == "__main__":
    unittest.main()
