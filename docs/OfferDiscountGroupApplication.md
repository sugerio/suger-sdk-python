# OfferDiscountGroupApplication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**azure_plan_external_id** | **str** | AzurePlanExternalID binds this rule to a single Azure plan (the plan&#39;s externalId). When set, the rule only claims dimensions whose plan-qualified key (&#x60;{planExternalId}.{meterId}&#x60;) starts with this id — this is what scopes a discount to one plan even when the same tag value exists on several plans. Empty means GLOBAL: the rule matches across all plans (the pre-feature behavior). AWS/GCP rules never set it (their dimension keys carry no plan prefix), and legacy data has it empty, so resolution of existing offers is unchanged. Azure-only; the frontend matcher reads the JSON name. | [optional] 
**discount_percentage** | **float** | DiscountPercentage is the group default applied to matched dimensions, 0-100. | [optional] 
**filter** | [**OfferDiscountGroupFilter**](OfferDiscountGroupFilter.md) | Filter is a snapshot of the group&#39;s filter — it survives later group edits/deletes. | [optional] 
**group_id** | **str** | GroupID references offer_discount_group.id; empty means an ad-hoc in-offer group. | [optional] 
**matched_keys** | **List[str]** | MatchedKeys are the resolved dimension keys, for audit/display only. | [optional] 
**overrides** | **Dict[str, float]** | Overrides is a per-dimension discount % keyed by dimension key. A dimension absent from this map uses DiscountPercentage. Stored as a percentage (not an absolute rate) so it survives list-price changes and unifies AWS/Azure/GCP. | [optional] 

## Example

```python
from suger_sdk_python.models.offer_discount_group_application import OfferDiscountGroupApplication

# TODO update the JSON string below
json = "{}"
# create an instance of OfferDiscountGroupApplication from a JSON string
offer_discount_group_application_instance = OfferDiscountGroupApplication.from_json(json)
# print the JSON string representation of the object
print(OfferDiscountGroupApplication.to_json())

# convert the object into a dict
offer_discount_group_application_dict = offer_discount_group_application_instance.to_dict()
# create an instance of OfferDiscountGroupApplication from a dict
offer_discount_group_application_from_dict = OfferDiscountGroupApplication.from_dict(offer_discount_group_application_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


