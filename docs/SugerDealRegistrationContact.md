# SugerDealRegistrationContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_deal_registration_contact import SugerDealRegistrationContact

# TODO update the JSON string below
json = "{}"
# create an instance of SugerDealRegistrationContact from a JSON string
suger_deal_registration_contact_instance = SugerDealRegistrationContact.from_json(json)
# print the JSON string representation of the object
print(SugerDealRegistrationContact.to_json())

# convert the object into a dict
suger_deal_registration_contact_dict = suger_deal_registration_contact_instance.to_dict()
# create an instance of SugerDealRegistrationContact from a dict
suger_deal_registration_contact_from_dict = SugerDealRegistrationContact.from_dict(suger_deal_registration_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


