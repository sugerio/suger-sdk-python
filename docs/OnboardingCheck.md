# OnboardingCheck

One readiness check row of the Get Started checklist's readiness step.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**blocking** | **bool** | Blocking checks gate the readiness step; non-blocking rows are recommendations or informational. | [optional] 
**integration_id** | **str** | The marketplace integration this row belongs to (multi-integration orgs). | [optional] 
**key** | [**OnboardingCheckKey**](OnboardingCheckKey.md) | Which check this row represents. | [optional] 
**reason** | **str** | Machine-readable reason when not green (e.g. DATA_FEED_NOT_ENROLLED). | [optional] 
**state** | [**OnboardingCheckState**](OnboardingCheckState.md) | green, pending (first sync in progress — not a failure), red, or unknown. | [optional] 

## Example

```python
from suger_sdk_python.models.onboarding_check import OnboardingCheck

# TODO update the JSON string below
json = "{}"
# create an instance of OnboardingCheck from a JSON string
onboarding_check_instance = OnboardingCheck.from_json(json)
# print the JSON string representation of the object
print(OnboardingCheck.to_json())

# convert the object into a dict
onboarding_check_dict = onboarding_check_instance.to_dict()
# create an instance of OnboardingCheck from a dict
onboarding_check_from_dict = OnboardingCheck.from_dict(onboarding_check_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


