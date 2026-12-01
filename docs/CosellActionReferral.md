# CosellActionReferral


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 
**external_id** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**partner** | **str** |  | [optional] 
**stage** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_action_referral import CosellActionReferral

# TODO update the JSON string below
json = "{}"
# create an instance of CosellActionReferral from a JSON string
cosell_action_referral_instance = CosellActionReferral.from_json(json)
# print the JSON string representation of the object
print(CosellActionReferral.to_json())

# convert the object into a dict
cosell_action_referral_dict = cosell_action_referral_instance.to_dict()
# create an instance of CosellActionReferral from a dict
cosell_action_referral_from_dict = CosellActionReferral.from_dict(cosell_action_referral_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


