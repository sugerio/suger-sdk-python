# CosellFailureRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**original_error** | **str** |  | [optional] 
**referral_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_failure_ref import CosellFailureRef

# TODO update the JSON string below
json = "{}"
# create an instance of CosellFailureRef from a JSON string
cosell_failure_ref_instance = CosellFailureRef.from_json(json)
# print the JSON string representation of the object
print(CosellFailureRef.to_json())

# convert the object into a dict
cosell_failure_ref_dict = cosell_failure_ref_instance.to_dict()
# create an instance of CosellFailureRef from a dict
cosell_failure_ref_from_dict = CosellFailureRef.from_dict(cosell_failure_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


