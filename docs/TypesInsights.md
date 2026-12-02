# TypesInsights


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**engagement_score** | **str** | EngagementScore represents a score assigned by AWS to indicate the level of engagement and potential success for the opportunity. This score helps partners prioritize their efforts. Type: String Valid Values: High | Medium | Low Required: No | [optional] 
**next_best_actions** | **str** | NextBestActions provides recommendations from AWS on the next best actions to take in order to move the opportunity forward and increase the likelihood of success. Type: String Required: No | [optional] 
**opportunity_quality** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesOpportunityQuality.md) | OpportunityQuality conveys an analytical assessment of how well the opportunity is positioned for co-sell success. Populated asynchronously by AWS&#39;s scoring system; nil until scored. | [optional] 
**recommendations** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesRecommendation.md) | Recommendations is the list of AI-generated suggestions to improve opportunity quality. Each entry identifies its source (Type), provides human-readable guidance (Details), and optionally includes metadata (Attributes). The list grows over time as new Type values are added. | [optional] 

## Example

```python
from suger_sdk_python.models.types_insights import TypesInsights

# TODO update the JSON string below
json = "{}"
# create an instance of TypesInsights from a JSON string
types_insights_instance = TypesInsights.from_json(json)
# print the JSON string representation of the object
print(TypesInsights.to_json())

# convert the object into a dict
types_insights_dict = types_insights_instance.to_dict()
# create an instance of TypesInsights from a dict
types_insights_from_dict = TypesInsights.from_dict(types_insights_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


