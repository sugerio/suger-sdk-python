# OrmEntitlementCancellationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** | CreatedAt holds the value of the \&quot;created_at\&quot; field. | [optional] 
**created_by** | [**LastModifiedBy**](LastModifiedBy.md) | CreatedBy holds the value of the \&quot;created_by\&quot; field. | [optional] 
**entitlement_id** | **str** | EntitlementID holds the value of the \&quot;entitlement_id\&quot; field. | [optional] 
**external_request_id** | **str** | ExternalRequestID holds the value of the \&quot;external_request_id\&quot; field. | [optional] 
**id** | **str** | ID of the ent. | [optional] 
**info** | [**EntitlementCancellationRequestInfo**](EntitlementCancellationRequestInfo.md) | Info holds the value of the \&quot;info\&quot; field. | [optional] 
**last_updated_at** | **datetime** | LastUpdatedAt holds the value of the \&quot;last_updated_at\&quot; field. | [optional] 
**organization_id** | **str** | OrganizationID holds the value of the \&quot;organization_id\&quot; field. | [optional] 
**partner** | **str** | Partner holds the value of the \&quot;partner\&quot; field. | [optional] 
**status** | **str** | Status holds the value of the \&quot;status\&quot; field. | [optional] 
**status_message** | **str** | StatusMessage holds the value of the \&quot;status_message\&quot; field. | [optional] 

## Example

```python
from suger_sdk_python.models.orm_entitlement_cancellation_request import OrmEntitlementCancellationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OrmEntitlementCancellationRequest from a JSON string
orm_entitlement_cancellation_request_instance = OrmEntitlementCancellationRequest.from_json(json)
# print the JSON string representation of the object
print(OrmEntitlementCancellationRequest.to_json())

# convert the object into a dict
orm_entitlement_cancellation_request_dict = orm_entitlement_cancellation_request_instance.to_dict()
# create an instance of OrmEntitlementCancellationRequest from a dict
orm_entitlement_cancellation_request_from_dict = OrmEntitlementCancellationRequest.from_dict(orm_entitlement_cancellation_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


