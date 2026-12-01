# GetOrganizationLicensesAndServicesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**licenses** | [**List[LicenseView]**](LicenseView.md) |  | [optional] 
**organization_id** | **str** |  | [optional] 
**services** | [**List[OrganizationServiceView]**](OrganizationServiceView.md) |  | [optional] 
**suger_contacts** | [**SugerContacts**](SugerContacts.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.get_organization_licenses_and_services_response import GetOrganizationLicensesAndServicesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetOrganizationLicensesAndServicesResponse from a JSON string
get_organization_licenses_and_services_response_instance = GetOrganizationLicensesAndServicesResponse.from_json(json)
# print the JSON string representation of the object
print(GetOrganizationLicensesAndServicesResponse.to_json())

# convert the object into a dict
get_organization_licenses_and_services_response_dict = get_organization_licenses_and_services_response_instance.to_dict()
# create an instance of GetOrganizationLicensesAndServicesResponse from a dict
get_organization_licenses_and_services_response_from_dict = GetOrganizationLicensesAndServicesResponse.from_dict(get_organization_licenses_and_services_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


