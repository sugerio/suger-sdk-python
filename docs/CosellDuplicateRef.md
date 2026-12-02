# CosellDuplicateRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**partner** | **str** |  | [optional] 
**referral_id** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_duplicate_ref import CosellDuplicateRef

# TODO update the JSON string below
json = "{}"
# create an instance of CosellDuplicateRef from a JSON string
cosell_duplicate_ref_instance = CosellDuplicateRef.from_json(json)
# print the JSON string representation of the object
print(CosellDuplicateRef.to_json())

# convert the object into a dict
cosell_duplicate_ref_dict = cosell_duplicate_ref_instance.to_dict()
# create an instance of CosellDuplicateRef from a dict
cosell_duplicate_ref_from_dict = CosellDuplicateRef.from_dict(cosell_duplicate_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


