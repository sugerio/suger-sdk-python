# SugerContacts


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_executive** | [**SugerContact**](SugerContact.md) |  | [optional] 
**customer_success** | [**SugerContact**](SugerContact.md) |  | [optional] 
**product_solution** | [**SugerContact**](SugerContact.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_contacts import SugerContacts

# TODO update the JSON string below
json = "{}"
# create an instance of SugerContacts from a JSON string
suger_contacts_instance = SugerContacts.from_json(json)
# print the JSON string representation of the object
print(SugerContacts.to_json())

# convert the object into a dict
suger_contacts_dict = suger_contacts_instance.to_dict()
# create an instance of SugerContacts from a dict
suger_contacts_from_dict = SugerContacts.from_dict(suger_contacts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


