# MicrosoftPartnerReferralContract


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** |  | [optional] 
**end_date_time** | **str** |  | [optional] 
**sign_date_time** | **str** |  | [optional] 
**start_date_time** | **str** |  | [optional] 
**term** | [**Partnerapiv1ContractTerm**](Partnerapiv1ContractTerm.md) | \&quot;Finite\&quot; or \&quot;Perpetual\&quot; | [optional] 
**value** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_partner_referral_contract import MicrosoftPartnerReferralContract

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftPartnerReferralContract from a JSON string
microsoft_partner_referral_contract_instance = MicrosoftPartnerReferralContract.from_json(json)
# print the JSON string representation of the object
print(MicrosoftPartnerReferralContract.to_json())

# convert the object into a dict
microsoft_partner_referral_contract_dict = microsoft_partner_referral_contract_instance.to_dict()
# create an instance of MicrosoftPartnerReferralContract from a dict
microsoft_partner_referral_contract_from_dict = MicrosoftPartnerReferralContract.from_dict(microsoft_partner_referral_contract_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


