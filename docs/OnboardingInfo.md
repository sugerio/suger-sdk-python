# OnboardingInfo

Persisted onboarding intent and notification markers for the organization.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dismissed** | **bool** | Org-scoped checklist dismissal. | [optional] 
**org_ready** | [**NotificationLease**](NotificationLease.md) | Read-only. Delivery state of the organization&#39;s onboarding-ready notification, which is sent at most once per organization. | [optional] 
**readiness_notified** | [**Dict[str, ReadinessNotifiedEntry]**](ReadinessNotifiedEntry.md) | Read-only. Per-integration notification markers, keyed by integration ID. | [optional] 
**skipped_steps** | **List[str]** | Org-scoped user intent: any member&#39;s skip applies to the org. Valid values: \&quot;crm\&quot;, \&quot;notification\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.onboarding_info import OnboardingInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OnboardingInfo from a JSON string
onboarding_info_instance = OnboardingInfo.from_json(json)
# print the JSON string representation of the object
print(OnboardingInfo.to_json())

# convert the object into a dict
onboarding_info_dict = onboarding_info_instance.to_dict()
# create an instance of OnboardingInfo from a dict
onboarding_info_from_dict = OnboardingInfo.from_dict(onboarding_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


