# OrganizationServiceView


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available** | **bool** |  | [optional] 
**display_name** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**id** | [**StructsServiceID**](StructsServiceID.md) |  | [optional] 
**over_quota** | **int** |  | [optional] 
**quota** | **int** |  | [optional] 
**quota_bearing** | **bool** |  | [optional] 
**quota_unit** | [**StructsQuotaUnit**](StructsQuotaUnit.md) |  | [optional] 
**quotas** | [**List[ProfessionalServicesQuotaPeriodView]**](ProfessionalServicesQuotaPeriodView.md) |  | [optional] 
**remaining** | **int** |  | [optional] 
**usage_mtd** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.organization_service_view import OrganizationServiceView

# TODO update the JSON string below
json = "{}"
# create an instance of OrganizationServiceView from a JSON string
organization_service_view_instance = OrganizationServiceView.from_json(json)
# print the JSON string representation of the object
print(OrganizationServiceView.to_json())

# convert the object into a dict
organization_service_view_dict = organization_service_view_instance.to_dict()
# create an instance of OrganizationServiceView from a dict
organization_service_view_from_dict = OrganizationServiceView.from_dict(organization_service_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


