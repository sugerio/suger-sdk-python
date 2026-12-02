# OpportunityFieldMapping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **str** |  | [optional] 
**close_date** | **str** |  | [optional] 
**currency_iso_code** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**probability** | **str** |  | [optional] 
**stage_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.opportunity_field_mapping import OpportunityFieldMapping

# TODO update the JSON string below
json = "{}"
# create an instance of OpportunityFieldMapping from a JSON string
opportunity_field_mapping_instance = OpportunityFieldMapping.from_json(json)
# print the JSON string representation of the object
print(OpportunityFieldMapping.to_json())

# convert the object into a dict
opportunity_field_mapping_dict = opportunity_field_mapping_instance.to_dict()
# create an instance of OpportunityFieldMapping from a dict
opportunity_field_mapping_from_dict = OpportunityFieldMapping.from_dict(opportunity_field_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


