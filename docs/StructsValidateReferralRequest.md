# StructsValidateReferralRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opportunity** | **object** | Opportunity is the bare partner opportunity, not a whole referral: the info.aceOpportunityV2 value (AWS), info.createMicrosoftReferralRequest (AZURE) or info.gcpOpportunityV2 (GCP). | [optional] 
**partner** | **str** | Partner is the cloud marketplace partner: \&quot;AWS\&quot;, \&quot;GCP\&quot;, or \&quot;AZURE\&quot;. | [optional] 
**referral_id** | **str** | ReferralID is the referral being validated, set only when validating an update to an existing referral. It is excluded from the same-title duplicate check, which would otherwise always report the referral under validation as its own duplicate: same organization, same partner, identical title, not yet concluded. Leave empty when validating a referral that does not exist yet. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_validate_referral_request import StructsValidateReferralRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StructsValidateReferralRequest from a JSON string
structs_validate_referral_request_instance = StructsValidateReferralRequest.from_json(json)
# print the JSON string representation of the object
print(StructsValidateReferralRequest.to_json())

# convert the object into a dict
structs_validate_referral_request_dict = structs_validate_referral_request_instance.to_dict()
# create an instance of StructsValidateReferralRequest from a dict
structs_validate_referral_request_from_dict = StructsValidateReferralRequest.from_dict(structs_validate_referral_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


