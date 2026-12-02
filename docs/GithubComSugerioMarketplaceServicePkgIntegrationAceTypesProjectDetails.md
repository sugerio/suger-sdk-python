# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**business_problem** | **str** | Describes the business problem that the project aims to solve. This information is crucial for understanding the project’s goals and objectives. Type: String Length Constraints: Minimum length of 20. Maximum length of 255. Required: Yes | [optional] 
**expected_customer_spend** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend.md) | Contains revenue estimates for the partner related to the project. This field provides an idea of the financial potential of the opportunity for the partner. Type: Array of ExpectedCustomerSpend objects Required: No | [optional] 
**target_completion_date** | **str** | Specifies the estimated date of project completion. This field helps track the project timeline and manage expectations. Type: String Pattern: ^[1-9][0-9]{3}-(0[1-9]|1[012])-(0[1-9]|[12][0-9]|3[01])$ Required: Yes | [optional] 
**title** | **str** | Specifies the title of the project. This title helps partners quickly identify and understand the focus of the project. Type: String Length Constraints: Minimum length of 0. Maximum length of 80. Required: Yes | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_project_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


