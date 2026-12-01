# PartnerContactInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact** | [**IdentityContact**](IdentityContact.md) | The identity contact | [optional] 
**partner_counts** | **Dict[str, int]** | Referral counts per partner (e.g., {\&quot;AWS\&quot;: 3, \&quot;AZURE\&quot;: 1}) | [optional] 

## Example

```python
from suger_sdk_python.models.partner_contact_info import PartnerContactInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PartnerContactInfo from a JSON string
partner_contact_info_instance = PartnerContactInfo.from_json(json)
# print the JSON string representation of the object
print(PartnerContactInfo.to_json())

# convert the object into a dict
partner_contact_info_dict = partner_contact_info_instance.to_dict()
# create an instance of PartnerContactInfo from a dict
partner_contact_info_from_dict = PartnerContactInfo.from_dict(partner_contact_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


