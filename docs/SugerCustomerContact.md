# SugerCustomerContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**role** | **str** | Role is free text: a job title or a buying role, e.g. \&quot;VP of Infrastructure\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_customer_contact import SugerCustomerContact

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCustomerContact from a JSON string
suger_customer_contact_instance = SugerCustomerContact.from_json(json)
# print the JSON string representation of the object
print(SugerCustomerContact.to_json())

# convert the object into a dict
suger_customer_contact_dict = suger_customer_contact_instance.to_dict()
# create an instance of SugerCustomerContact from a dict
suger_customer_contact_from_dict = SugerCustomerContact.from_dict(suger_customer_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


