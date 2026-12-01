# OnboardingStep

One derived step of the Get Started checklist.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checks** | [**List[OnboardingCheck]**](OnboardingCheck.md) | Readiness detail rows; present on the readiness step only. | [optional] 
**key** | [**OnboardingStepKey**](OnboardingStepKey.md) |  | [optional] 
**state** | [**OnboardingStepState**](OnboardingStepState.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.onboarding_step import OnboardingStep

# TODO update the JSON string below
json = "{}"
# create an instance of OnboardingStep from a JSON string
onboarding_step_instance = OnboardingStep.from_json(json)
# print the JSON string representation of the object
print(OnboardingStep.to_json())

# convert the object into a dict
onboarding_step_dict = onboarding_step_instance.to_dict()
# create an instance of OnboardingStep from a dict
onboarding_step_from_dict = OnboardingStep.from_dict(onboarding_step_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


