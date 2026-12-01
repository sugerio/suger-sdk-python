# OfferDiscountGroupCondition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** | Category scopes the condition to a tag category (free-form, e.g. region/keyword/model). | [optional] 
**operator** | [**DiscountGroupOperator**](DiscountGroupOperator.md) | Operator is one of IS_ALL (all-of), IS_NOT_ALL (not-all), IS_IN (any-of), IS_NOT_IN (none-of). | [optional] 
**tags** | **List[str]** | Tags are the tag names this condition tests against. | [optional] 

## Example

```python
from suger_sdk_python.models.offer_discount_group_condition import OfferDiscountGroupCondition

# TODO update the JSON string below
json = "{}"
# create an instance of OfferDiscountGroupCondition from a JSON string
offer_discount_group_condition_instance = OfferDiscountGroupCondition.from_json(json)
# print the JSON string representation of the object
print(OfferDiscountGroupCondition.to_json())

# convert the object into a dict
offer_discount_group_condition_dict = offer_discount_group_condition_instance.to_dict()
# create an instance of OfferDiscountGroupCondition from a dict
offer_discount_group_condition_from_dict = OfferDiscountGroupCondition.from_dict(offer_discount_group_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


