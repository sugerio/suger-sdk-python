# OracleCcePartnerContactsWrite


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **str** |  | [optional] 
**contacts** | [**List[OracleCceSalesRep]**](OracleCceSalesRep.md) |  | [optional] 
**last_correlation_id** | **str** |  | [optional] 
**last_error_code** | **str** |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**request_id** | **str** | RequestID is the ORCL-RequestId, persisted before the first send and reused on resends. | [optional] 
**state** | [**StructsOracleCceDecisionState**](StructsOracleCceDecisionState.md) |  | [optional] 
**submitted_at** | **str** |  | [optional] 
**submitted_by** | **str** | SubmittedBy is the email of the person who added the reps; empty when the CRM field mapping (the outbound sync) did. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_partner_contacts_write import OracleCcePartnerContactsWrite

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCcePartnerContactsWrite from a JSON string
oracle_cce_partner_contacts_write_instance = OracleCcePartnerContactsWrite.from_json(json)
# print the JSON string representation of the object
print(OracleCcePartnerContactsWrite.to_json())

# convert the object into a dict
oracle_cce_partner_contacts_write_dict = oracle_cce_partner_contacts_write_instance.to_dict()
# create an instance of OracleCcePartnerContactsWrite from a dict
oracle_cce_partner_contacts_write_from_dict = OracleCcePartnerContactsWrite.from_dict(oracle_cce_partner_contacts_write_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


