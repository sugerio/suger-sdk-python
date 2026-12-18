# OracleSupportContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | Email is the contact&#39;s email address. | [optional] 
**name** | **str** | Name is the contact&#39;s name. | [optional] 
**phone** | **str** | Phone is the contact&#39;s phone number. | [optional] 
**subject** | **str** | Subject is what the contact handles, e.g. Technical support. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_support_contact import OracleSupportContact

# TODO update the JSON string below
json = "{}"
# create an instance of OracleSupportContact from a JSON string
oracle_support_contact_instance = OracleSupportContact.from_json(json)
# print the JSON string representation of the object
print(OracleSupportContact.to_json())

# convert the object into a dict
oracle_support_contact_dict = oracle_support_contact_instance.to_dict()
# create an instance of OracleSupportContact from a dict
oracle_support_contact_from_dict = OracleSupportContact.from_dict(oracle_support_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


