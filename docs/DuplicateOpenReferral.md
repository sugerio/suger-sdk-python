# DuplicateOpenReferral


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_id** | **str** | ExternalID is the partner-side opportunity ID; empty until the referral has been submitted to the partner. | [optional] 
**partner** | **str** | Partner always equals the partner in the request. | [optional] 
**referral_id** | **str** | ReferralID is the Suger-side referral ID. | [optional] 
**status** | **str** | Status is the unified Suger status, always one of the not-yet-concluded set. | [optional] 
**title** | **str** | Title is the title as stored, not the normalised form used for comparison, so the reader sees what was actually recorded. | [optional] 

## Example

```python
from suger_sdk_python.models.duplicate_open_referral import DuplicateOpenReferral

# TODO update the JSON string below
json = "{}"
# create an instance of DuplicateOpenReferral from a JSON string
duplicate_open_referral_instance = DuplicateOpenReferral.from_json(json)
# print the JSON string representation of the object
print(DuplicateOpenReferral.to_json())

# convert the object into a dict
duplicate_open_referral_dict = duplicate_open_referral_instance.to_dict()
# create an instance of DuplicateOpenReferral from a dict
duplicate_open_referral_from_dict = DuplicateOpenReferral.from_dict(duplicate_open_referral_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


