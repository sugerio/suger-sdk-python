# StructsValidateReferralFieldError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_fixable** | **bool** | AutoFixable says whether the AI auto-fix that runs when an AWS or GCP referral is created may repair this error, if the organization&#39;s AI credit and AI policy let it run. False means only the seller can fix it, on the deal or in its field mapping; the one exception is an AWS postal-code error, which clears when the fix sets a country without postal codes (such as the UAE). Absent for AZURE, whose create fills values in by fixed rules instead, and for an error that names no field. | [optional] 
**var_field** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_validate_referral_field_error import StructsValidateReferralFieldError

# TODO update the JSON string below
json = "{}"
# create an instance of StructsValidateReferralFieldError from a JSON string
structs_validate_referral_field_error_instance = StructsValidateReferralFieldError.from_json(json)
# print the JSON string representation of the object
print(StructsValidateReferralFieldError.to_json())

# convert the object into a dict
structs_validate_referral_field_error_dict = structs_validate_referral_field_error_instance.to_dict()
# create an instance of StructsValidateReferralFieldError from a dict
structs_validate_referral_field_error_from_dict = StructsValidateReferralFieldError.from_dict(structs_validate_referral_field_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


