# TypesProspectList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Id is the engagement group id, the value SearchEngagements takes as GroupId. | [optional] 
**name** | **str** | Name is the list&#39;s name in AWS Partner Central. | [optional] 
**readiness_level** | **str** | ReadinessLevel is the list&#39;s recommended call to action: SalesReady, MarketingReady or LowPotential. | [optional] 

## Example

```python
from suger_sdk_python.models.types_prospect_list import TypesProspectList

# TODO update the JSON string below
json = "{}"
# create an instance of TypesProspectList from a JSON string
types_prospect_list_instance = TypesProspectList.from_json(json)
# print the JSON string representation of the object
print(TypesProspectList.to_json())

# convert the object into a dict
types_prospect_list_dict = types_prospect_list_instance.to_dict()
# create an instance of TypesProspectList from a dict
types_prospect_list_from_dict = TypesProspectList.from_dict(types_prospect_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


