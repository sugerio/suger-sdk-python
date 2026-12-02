# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**business_use_case** | **str** | Project Plan/Checklist\&quot;, \&quot;Innovation Plan\&quot;, \&quot;Marketing Plan\&quot;, \&quot; Proof of Cost\&quot;, \&quot;Assess Analysis Report\&quot;, \&quot;Well Architected Review Report\&quot;, \&quot;Success Criteria Report\&quot;, \&quot;Customer Sign Off Template\&quot;, \&quot;Partner Sign Off Template\&quot;, \&quot;Customer Satisfaction Survey (CSAT)\&quot;, \&quot;Migration Capability Review\&quot;, \&quot;Other\&quot; | [optional] 
**created_at** | **str** |  | [optional] 
**file_name** | **str** | ^[a-zA-Z0-9._-]+$ | [optional] 
**file_status** | **str** | PENDING, SUCCEDED, FAILED | [optional] 
**file_type** | **str** | Valid mime type:application/msword, application/vnd.openxmlformats-officedocument.wordprocessingml.document, application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/vnd.openxmlformats-officedocument.presentationml.presentation, application/pdf, image/png, image/jpeg, image/svg+xml, text/csv | [optional] 
**file_uri** | **str** |  | [optional] 
**updated_at** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesFileDetail.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_file_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


