# EntityFieldRecipient


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | [**EntityField**](EntityField.md) |  | [optional] 
**label** | **str** | Label is the human-readable label shown on the recipient pill in the console. Optional. | [optional] 

## Example

```python
from suger_sdk_python.models.entity_field_recipient import EntityFieldRecipient

# TODO update the JSON string below
json = "{}"
# create an instance of EntityFieldRecipient from a JSON string
entity_field_recipient_instance = EntityFieldRecipient.from_json(json)
# print the JSON string representation of the object
print(EntityFieldRecipient.to_json())

# convert the object into a dict
entity_field_recipient_dict = entity_field_recipient_instance.to_dict()
# create an instance of EntityFieldRecipient from a dict
entity_field_recipient_from_dict = EntityFieldRecipient.from_dict(entity_field_recipient_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


