# AccountFieldMapping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_country** | **str** |  | [optional] 
**industry** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**number_of_employees** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**website** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.account_field_mapping import AccountFieldMapping

# TODO update the JSON string below
json = "{}"
# create an instance of AccountFieldMapping from a JSON string
account_field_mapping_instance = AccountFieldMapping.from_json(json)
# print the JSON string representation of the object
print(AccountFieldMapping.to_json())

# convert the object into a dict
account_field_mapping_dict = account_field_mapping_instance.to_dict()
# create an instance of AccountFieldMapping from a dict
account_field_mapping_from_dict = AccountFieldMapping.from_dict(account_field_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


