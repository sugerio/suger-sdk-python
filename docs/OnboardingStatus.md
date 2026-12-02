# OnboardingStatus

The organization's Get Started onboarding status, derived live from its actual configuration.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**completed_count** | **int** | Number of done steps (skipped steps never count). | [optional] 
**dismissed** | **bool** | Org-scoped checklist dismissal (page stays reachable). | [optional] 
**skipped_steps** | **List[str]** | Raw persisted skip intent, verbatim. Distinct from step.state &#x3D;&#x3D; \&quot;skipped\&quot;: derived-done overrides skip for RENDERING, so a skipped step that later completes shows done while its intent stays here. To change it, send this list back — modified — to UpdateOnboardingInfo (PATCH /org/{orgId}/onboarding/info), whose skippedSteps is a full replacement array. Build that array from THIS list; rebuilding it from the visible step states silently erases intent hidden behind steps that have since completed. Never omitted (empty &#x3D; []). | [optional] 
**steps** | [**List[OnboardingStep]**](OnboardingStep.md) |  | [optional] 
**total_count** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.onboarding_status import OnboardingStatus

# TODO update the JSON string below
json = "{}"
# create an instance of OnboardingStatus from a JSON string
onboarding_status_instance = OnboardingStatus.from_json(json)
# print the JSON string representation of the object
print(OnboardingStatus.to_json())

# convert the object into a dict
onboarding_status_dict = onboarding_status_instance.to_dict()
# create an instance of OnboardingStatus from a dict
onboarding_status_from_dict = OnboardingStatus.from_dict(onboarding_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


