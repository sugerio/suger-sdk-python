# ProfessionalServicesQuotaPeriodView


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_by_display_name** | **str** |  | [optional] 
**created_by_user_id** | **str** |  | [optional] 
**creation_time** | **str** |  | [optional] 
**end_date** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**last_update_time** | **str** |  | [optional] 
**last_updated_by_display_name** | **str** |  | [optional] 
**last_updated_by_user_id** | **str** |  | [optional] 
**quota_minutes** | **int** |  | [optional] 
**start_date** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.professional_services_quota_period_view import ProfessionalServicesQuotaPeriodView

# TODO update the JSON string below
json = "{}"
# create an instance of ProfessionalServicesQuotaPeriodView from a JSON string
professional_services_quota_period_view_instance = ProfessionalServicesQuotaPeriodView.from_json(json)
# print the JSON string representation of the object
print(ProfessionalServicesQuotaPeriodView.to_json())

# convert the object into a dict
professional_services_quota_period_view_dict = professional_services_quota_period_view_instance.to_dict()
# create an instance of ProfessionalServicesQuotaPeriodView from a dict
professional_services_quota_period_view_from_dict = ProfessionalServicesQuotaPeriodView.from_dict(professional_services_quota_period_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


