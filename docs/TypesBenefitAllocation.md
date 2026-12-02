# TypesBenefitAllocation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**applicable_benefit_ids** | **List[str]** | The IDs of other benefits that this particular benefit allocation is applicable for. | [optional] 
**arn** | **str** |  | [optional] 
**benefit_application_id** | **str** |  | [optional] 
**benefit_id** | **str** |  | [optional] 
**catalog** | **str** |  | [optional] 
**created_at** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**expires_at** | **str** |  | [optional] 
**fulfillment_detail** | **object** |  | [optional] 
**fulfillment_types** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFulfillmentType]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFulfillmentType.md) |  | [optional] 
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**starts_at** | **str** |  | [optional] 
**status** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesBenefitAllocationStatus**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesBenefitAllocationStatus.md) |  | [optional] 
**status_reason** | **str** |  | [optional] 
**updated_at** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_benefit_allocation import TypesBenefitAllocation

# TODO update the JSON string below
json = "{}"
# create an instance of TypesBenefitAllocation from a JSON string
types_benefit_allocation_instance = TypesBenefitAllocation.from_json(json)
# print the JSON string representation of the object
print(TypesBenefitAllocation.to_json())

# convert the object into a dict
types_benefit_allocation_dict = types_benefit_allocation_instance.to_dict()
# create an instance of TypesBenefitAllocation from a dict
types_benefit_allocation_from_dict = TypesBenefitAllocation.from_dict(types_benefit_allocation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


