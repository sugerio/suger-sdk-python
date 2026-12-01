# MicrosoftReferralSet


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connected** | [**List[MicrosoftPartnerReferral]**](MicrosoftPartnerReferral.md) |  | [optional] 
**var_self** | [**MicrosoftPartnerReferral**](MicrosoftPartnerReferral.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_referral_set import MicrosoftReferralSet

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftReferralSet from a JSON string
microsoft_referral_set_instance = MicrosoftReferralSet.from_json(json)
# print the JSON string representation of the object
print(MicrosoftReferralSet.to_json())

# convert the object into a dict
microsoft_referral_set_dict = microsoft_referral_set_instance.to_dict()
# create an instance of MicrosoftReferralSet from a dict
microsoft_referral_set_from_dict = MicrosoftReferralSet.from_dict(microsoft_referral_set_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


