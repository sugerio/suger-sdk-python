# SugerOpportunityRegistrationTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_opportunity_registration_template import SugerOpportunityRegistrationTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of SugerOpportunityRegistrationTemplate from a JSON string
suger_opportunity_registration_template_instance = SugerOpportunityRegistrationTemplate.from_json(json)
# print the JSON string representation of the object
print(SugerOpportunityRegistrationTemplate.to_json())

# convert the object into a dict
suger_opportunity_registration_template_dict = suger_opportunity_registration_template_instance.to_dict()
# create an instance of SugerOpportunityRegistrationTemplate from a dict
suger_opportunity_registration_template_from_dict = SugerOpportunityRegistrationTemplate.from_dict(suger_opportunity_registration_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


