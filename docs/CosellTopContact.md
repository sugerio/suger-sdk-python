# CosellTopContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**partner** | **str** |  | [optional] 
**referrals** | **int** |  | [optional] 
**win_rate** | **str** |  | [optional] 
**won_count** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_top_contact import CosellTopContact

# TODO update the JSON string below
json = "{}"
# create an instance of CosellTopContact from a JSON string
cosell_top_contact_instance = CosellTopContact.from_json(json)
# print the JSON string representation of the object
print(CosellTopContact.to_json())

# convert the object into a dict
cosell_top_contact_dict = cosell_top_contact_instance.to_dict()
# create an instance of CosellTopContact from a dict
cosell_top_contact_from_dict = CosellTopContact.from_dict(cosell_top_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


