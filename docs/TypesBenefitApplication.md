# TypesBenefitApplication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**arn** | **str** |  | [optional] 
**associated_resources** | **List[str]** |  | [optional] 
**attributes** | **Dict[str, str]** |  | [optional] 
**benefit_application_details** | **object** |  | [optional] 
**benefit_id** | **str** |  | [optional] 
**catalog** | **str** |  | [optional] 
**created_at** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**file_details** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail.md) |  | [optional] 
**fulfillment_types** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFulfillmentType]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFulfillmentType.md) |  | [optional] 
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**partner_contacts** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesContact]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesContact.md) |  | [optional] 
**programs** | **List[str]** |  | [optional] 
**revision** | **str** |  | [optional] 
**stage** | **str** |  | [optional] 
**status** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesBenefitApplicationStatus**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesBenefitApplicationStatus.md) |  | [optional] 
**status_reason** | **str** |  | [optional] 
**status_reason_codes** | **List[str]** |  | [optional] 
**updated_at** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_benefit_application import TypesBenefitApplication

# TODO update the JSON string below
json = "{}"
# create an instance of TypesBenefitApplication from a JSON string
types_benefit_application_instance = TypesBenefitApplication.from_json(json)
# print the JSON string representation of the object
print(TypesBenefitApplication.to_json())

# convert the object into a dict
types_benefit_application_dict = types_benefit_application_instance.to_dict()
# create an instance of TypesBenefitApplication from a dict
types_benefit_application_from_dict = TypesBenefitApplication.from_dict(types_benefit_application_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


