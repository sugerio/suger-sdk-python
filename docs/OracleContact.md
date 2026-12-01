# OracleContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | Email is the contact&#39;s email address. | [optional] 
**first_name** | **str** | FirstName is the contact&#39;s first name. | [optional] 
**last_name** | **str** | LastName is the contact&#39;s last name. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_contact import OracleContact

# TODO update the JSON string below
json = "{}"
# create an instance of OracleContact from a JSON string
oracle_contact_instance = OracleContact.from_json(json)
# print the JSON string representation of the object
print(OracleContact.to_json())

# convert the object into a dict
oracle_contact_dict = oracle_contact_instance.to_dict()
# create an instance of OracleContact from a dict
oracle_contact_from_dict = OracleContact.from_dict(oracle_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


