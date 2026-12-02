# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**score** | **int** | Score is the deal quality (0-100) based on content completeness and sales methodology. Pointer because nil means \&quot;not yet scored\&quot; — distinct from a real 0. | [optional] 
**trend** | **str** | Trend indicates the direction the Score is moving over time. Values are extensible. Known Values: Improving | Declining | No Change | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_opportunity_quality_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


