# EntityFieldOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | [**EntityField**](EntityField.md) |  | [optional] 
**label** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.entity_field_option import EntityFieldOption

# TODO update the JSON string below
json = "{}"
# create an instance of EntityFieldOption from a JSON string
entity_field_option_instance = EntityFieldOption.from_json(json)
# print the JSON string representation of the object
print(EntityFieldOption.to_json())

# convert the object into a dict
entity_field_option_dict = entity_field_option_instance.to_dict()
# create an instance of EntityFieldOption from a dict
entity_field_option_from_dict = EntityFieldOption.from_dict(entity_field_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


