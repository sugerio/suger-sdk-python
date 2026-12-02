# SugerContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_contact import SugerContact

# TODO update the JSON string below
json = "{}"
# create an instance of SugerContact from a JSON string
suger_contact_instance = SugerContact.from_json(json)
# print the JSON string representation of the object
print(SugerContact.to_json())

# convert the object into a dict
suger_contact_dict = suger_contact_instance.to_dict()
# create an instance of SugerContact from a dict
suger_contact_from_dict = SugerContact.from_dict(suger_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


