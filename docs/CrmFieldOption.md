# CrmFieldOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**crm** | [**CrmSource**](CrmSource.md) |  | [optional] 
**label** | **str** |  | [optional] 
**path** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.crm_field_option import CrmFieldOption

# TODO update the JSON string below
json = "{}"
# create an instance of CrmFieldOption from a JSON string
crm_field_option_instance = CrmFieldOption.from_json(json)
# print the JSON string representation of the object
print(CrmFieldOption.to_json())

# convert the object into a dict
crm_field_option_dict = crm_field_option_instance.to_dict()
# create an instance of CrmFieldOption from a dict
crm_field_option_from_dict = CrmFieldOption.from_dict(crm_field_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


