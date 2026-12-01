# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes** | **Dict[str, str]** | Attributes is optional, recommendation-type-specific metadata. May be empty. | [optional] 
**details** | **str** | Details is the human-readable recommendation text. Always present. | [optional] 
**type** | **str** | Type is the recommendation source. Always present. Known Values: OpportunityQuality | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_recommendation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


