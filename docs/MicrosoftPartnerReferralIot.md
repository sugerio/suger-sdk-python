# MicrosoftPartnerReferralIot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attach_services** | **bool** |  | [optional] 
**azure_certified_device** | **bool** |  | [optional] 
**customer_license_agreement_number** | **object** |  | [optional] 
**device_category** | **object** |  | [optional] 
**silicon_type** | **object** |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_partner_referral_iot import MicrosoftPartnerReferralIot

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftPartnerReferralIot from a JSON string
microsoft_partner_referral_iot_instance = MicrosoftPartnerReferralIot.from_json(json)
# print the JSON string representation of the object
print(MicrosoftPartnerReferralIot.to_json())

# convert the object into a dict
microsoft_partner_referral_iot_dict = microsoft_partner_referral_iot_instance.to_dict()
# create an instance of MicrosoftPartnerReferralIot from a dict
microsoft_partner_referral_iot_from_dict = MicrosoftPartnerReferralIot.from_dict(microsoft_partner_referral_iot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


