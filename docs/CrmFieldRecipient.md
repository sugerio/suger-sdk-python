# CrmFieldRecipient


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**crm** | [**CrmSource**](CrmSource.md) | The CRM the path is evaluated against. | [optional] 
**label** | **str** | Label is the human-readable label shown on the recipient pill in the console. Optional; the console falls back to the Path string when Label is empty. | [optional] 
**path** | **str** | The dotted field path rooted at the linked CRM record.   Salesforce: SOQL relationship traversal (e.g. \&quot;Owner.Email\&quot;,               \&quot;Account.Owner.Email\&quot;, \&quot;_PrimaryContact.Email\&quot;).   HubSpot:    a curated alias from the seed list (no arbitrary traversal). | [optional] 

## Example

```python
from suger_sdk_python.models.crm_field_recipient import CrmFieldRecipient

# TODO update the JSON string below
json = "{}"
# create an instance of CrmFieldRecipient from a JSON string
crm_field_recipient_instance = CrmFieldRecipient.from_json(json)
# print the JSON string representation of the object
print(CrmFieldRecipient.to_json())

# convert the object into a dict
crm_field_recipient_dict = crm_field_recipient_instance.to_dict()
# create an instance of CrmFieldRecipient from a dict
crm_field_recipient_from_dict = CrmFieldRecipient.from_dict(crm_field_recipient_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


