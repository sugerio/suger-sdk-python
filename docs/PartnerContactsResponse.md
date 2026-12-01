# PartnerContactsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_domain** | **str** | The buyer company domain used for the query | [optional] 
**contacts** | [**List[PartnerContactInfo]**](PartnerContactInfo.md) | Partner contacts with their referral counts per partner | [optional] 

## Example

```python
from suger_sdk_python.models.partner_contacts_response import PartnerContactsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PartnerContactsResponse from a JSON string
partner_contacts_response_instance = PartnerContactsResponse.from_json(json)
# print the JSON string representation of the object
print(PartnerContactsResponse.to_json())

# convert the object into a dict
partner_contacts_response_dict = partner_contacts_response_instance.to_dict()
# create an instance of PartnerContactsResponse from a dict
partner_contacts_response_from_dict = PartnerContactsResponse.from_dict(partner_contacts_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


