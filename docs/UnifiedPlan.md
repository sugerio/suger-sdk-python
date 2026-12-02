# UnifiedPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commits** | [**List[UnifiedCommit]**](UnifiedCommit.md) | Commits are the non-usage, recurring / committed fees. AWS -&gt; Entitled commit dimensions (ConfigurableUpfrontPricingTerm). Azure -&gt; the plan&#39;s recurrentPrice (a flat monthly/annual subscription fee — NOT a contractual commitment; named \&quot;commits\&quot; only for cross-partner consistency with the AWS model). GCP -&gt; subscription / fixed price. | [optional] 
**dimensions** | [**List[UnifiedDimension]**](UnifiedDimension.md) | Dimensions are the per-unit metered charges. AWS -&gt; ExternallyMetered dimensions (UsageBasedPricingTerm). Azure -&gt; the plan&#39;s customMeters. GCP -&gt; usage fees / metrics. | [optional] 
**plan_id** | **str** | PlanId locates the plan. AWS: omit/\&quot;\&quot; (single implicit default offer). Azure: plan.identity.externalId. GCP: purchase option / service level name. | [optional] 
**state** | **str** | State changes the plan lifecycle. Azure only (AWS/GCP ignore it): active -&gt; generallyAvailable, deprecated -&gt; deprecated, hidden -&gt; plan visibility \&quot;hidden\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.unified_plan import UnifiedPlan

# TODO update the JSON string below
json = "{}"
# create an instance of UnifiedPlan from a JSON string
unified_plan_instance = UnifiedPlan.from_json(json)
# print the JSON string representation of the object
print(UnifiedPlan.to_json())

# convert the object into a dict
unified_plan_dict = unified_plan_instance.to_dict()
# create an instance of UnifiedPlan from a dict
unified_plan_from_dict = UnifiedPlan.from_dict(unified_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


