# OfferSetInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_solution_id** | **str** |  | [optional] 
**buyer_aws_account_ids** | **List[str]** |  | [optional] 
**buyer_notes** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.offer_set_info import OfferSetInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OfferSetInfo from a JSON string
offer_set_info_instance = OfferSetInfo.from_json(json)
# print the JSON string representation of the object
print(OfferSetInfo.to_json())

# convert the object into a dict
offer_set_info_dict = offer_set_info_instance.to_dict()
# create an instance of OfferSetInfo from a dict
offer_set_info_from_dict = OfferSetInfo.from_dict(offer_set_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


