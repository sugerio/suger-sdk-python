# AllowedAIIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_model** | **str** |  | [optional] 
**partner** | [**Partner**](Partner.md) |  | [optional] 
**service** | [**PartnerService**](PartnerService.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.allowed_ai_integration import AllowedAIIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of AllowedAIIntegration from a JSON string
allowed_ai_integration_instance = AllowedAIIntegration.from_json(json)
# print the JSON string representation of the object
print(AllowedAIIntegration.to_json())

# convert the object into a dict
allowed_ai_integration_dict = allowed_ai_integration_instance.to_dict()
# create an instance of AllowedAIIntegration from a dict
allowed_ai_integration_from_dict = AllowedAIIntegration.from_dict(allowed_ai_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


