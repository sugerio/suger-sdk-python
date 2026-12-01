# StructsValidateReferralResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duplicate_open_referrals** | [**List[DuplicateOpenReferral]**](DuplicateOpenReferral.md) | DuplicateOpenReferrals lists existing referrals in the same organization and for the same partner whose normalised title matches and whose status is not yet concluded.  It does not affect Valid and does not block creation. Two referrals can legitimately share a title — a renewal, or a phased project — so blocking outright would stand in the way of real work. This informs the seller and leaves the decision to them. The field is additive, so existing consumers ignore it. | [optional] 
**errors** | [**List[StructsValidateReferralFieldError]**](StructsValidateReferralFieldError.md) |  | [optional] 
**normalized_opportunity** | **object** | NormalizedOpportunity is the opportunity after the partner validator&#39;s own normalisation -- the payload the partner would actually receive.  The validators silently DROP values they cannot accept and raise no error for any of it: an AWS account ID failing the pattern is blanked, additional comments over 255 characters are truncated, an unparseable SoftwareRevenue amount or date is blanked, and the whole SoftwareRevenue block is dropped unless the org&#39;s ACE partner type is ISV Accelerator or SaaS Revenue Recognition (cosell/aws/create_referral_validator.go:635-643, :769-789, applySoftwareRevenueRules). So a caller that shows the pre-validation payload shows values that will never arrive, with nothing to indicate it.  The handler already computes this -- Validate mutates the opportunity in place -- and used to throw it away. Additive: existing consumers ignore it. | [optional] 
**valid** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_validate_referral_response import StructsValidateReferralResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StructsValidateReferralResponse from a JSON string
structs_validate_referral_response_instance = StructsValidateReferralResponse.from_json(json)
# print the JSON string representation of the object
print(StructsValidateReferralResponse.to_json())

# convert the object into a dict
structs_validate_referral_response_dict = structs_validate_referral_response_instance.to_dict()
# create an instance of StructsValidateReferralResponse from a dict
structs_validate_referral_response_from_dict = StructsValidateReferralResponse.from_dict(structs_validate_referral_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


