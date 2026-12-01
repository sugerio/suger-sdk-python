# PartnerChampionContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact_id** | **str** | ContactID is the CRM contact record ID. | [optional] 
**email** | **str** | Email is the contact&#39;s email address. | [optional] 
**name** | **str** | Name is the contact&#39;s full name. | [optional] 
**title** | **str** | Title is the contact&#39;s job title. | [optional] 

## Example

```python
from suger_sdk_python.models.partner_champion_contact import PartnerChampionContact

# TODO update the JSON string below
json = "{}"
# create an instance of PartnerChampionContact from a JSON string
partner_champion_contact_instance = PartnerChampionContact.from_json(json)
# print the JSON string representation of the object
print(PartnerChampionContact.to_json())

# convert the object into a dict
partner_champion_contact_dict = partner_champion_contact_instance.to_dict()
# create an instance of PartnerChampionContact from a dict
partner_champion_contact_from_dict = PartnerChampionContact.from_dict(partner_champion_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


