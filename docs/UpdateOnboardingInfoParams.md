# UpdateOnboardingInfoParams

Onboarding intent update (skip/dismiss). Omitted fields are left unchanged.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dismissed** | **bool** | Set or clear the org-scoped checklist dismissal. | [optional] 
**skipped_steps** | **List[str]** | Full replacement list of skipped step keys. Valid values: \&quot;crm\&quot;, \&quot;notification\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.update_onboarding_info_params import UpdateOnboardingInfoParams

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateOnboardingInfoParams from a JSON string
update_onboarding_info_params_instance = UpdateOnboardingInfoParams.from_json(json)
# print the JSON string representation of the object
print(UpdateOnboardingInfoParams.to_json())

# convert the object into a dict
update_onboarding_info_params_dict = update_onboarding_info_params_instance.to_dict()
# create an instance of UpdateOnboardingInfoParams from a dict
update_onboarding_info_params_from_dict = UpdateOnboardingInfoParams.from_dict(update_onboarding_info_params_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


