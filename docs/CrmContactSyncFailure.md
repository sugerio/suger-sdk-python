# CrmContactSyncFailure


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact_type** | **str** | ContactType is the contact&#39;s role on the cloud team: the ACE role (e.g. \&quot;AWS Sales Rep\&quot;) for AWS, the person&#39;s title for Azure. | [optional] 
**crm** | [**Partner**](Partner.md) | CRM is the CRM that refused the contact: SALESFORCE or HUBSPOT. | [optional] 
**email** | **str** | Email of the contact, as the cloud partner sent it. | [optional] 
**first_failed_at** | **datetime** | FirstFailedAt is when the contact first failed; it stays put while the contact keeps failing. | [optional] 
**last_failed_at** | **datetime** | LastFailedAt is when the contact last failed. | [optional] 
**message** | **str** | Message is the CRM&#39;s error message, verbatim. | [optional] 
**reason** | [**CrmContactSyncFailureReason**](CrmContactSyncFailureReason.md) |  | [optional] 
**status_code** | **str** | StatusCode is the CRM&#39;s error code (e.g. DUPLICATES_DETECTED), or the HTTP status for HubSpot. | [optional] 

## Example

```python
from suger_sdk_python.models.crm_contact_sync_failure import CrmContactSyncFailure

# TODO update the JSON string below
json = "{}"
# create an instance of CrmContactSyncFailure from a JSON string
crm_contact_sync_failure_instance = CrmContactSyncFailure.from_json(json)
# print the JSON string representation of the object
print(CrmContactSyncFailure.to_json())

# convert the object into a dict
crm_contact_sync_failure_dict = crm_contact_sync_failure_instance.to_dict()
# create an instance of CrmContactSyncFailure from a dict
crm_contact_sync_failure_from_dict = CrmContactSyncFailure.from_dict(crm_contact_sync_failure_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


