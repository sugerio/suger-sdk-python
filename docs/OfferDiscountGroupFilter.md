# OfferDiscountGroupFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | [**List[OfferDiscountGroupCondition]**](OfferDiscountGroupCondition.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.offer_discount_group_filter import OfferDiscountGroupFilter

# TODO update the JSON string below
json = "{}"
# create an instance of OfferDiscountGroupFilter from a JSON string
offer_discount_group_filter_instance = OfferDiscountGroupFilter.from_json(json)
# print the JSON string representation of the object
print(OfferDiscountGroupFilter.to_json())

# convert the object into a dict
offer_discount_group_filter_dict = offer_discount_group_filter_instance.to_dict()
# create an instance of OfferDiscountGroupFilter from a dict
offer_discount_group_filter_from_dict = OfferDiscountGroupFilter.from_dict(offer_discount_group_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


