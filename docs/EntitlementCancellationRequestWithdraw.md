# EntitlementCancellationRequestWithdraw


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cancellation_reason** | **str** | CancellationReason is the reason for withdrawing the cancellation request. | [optional] 

## Example

```python
from suger_sdk_python.models.entitlement_cancellation_request_withdraw import EntitlementCancellationRequestWithdraw

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementCancellationRequestWithdraw from a JSON string
entitlement_cancellation_request_withdraw_instance = EntitlementCancellationRequestWithdraw.from_json(json)
# print the JSON string representation of the object
print(EntitlementCancellationRequestWithdraw.to_json())

# convert the object into a dict
entitlement_cancellation_request_withdraw_dict = entitlement_cancellation_request_withdraw_instance.to_dict()
# create an instance of EntitlementCancellationRequestWithdraw from a dict
entitlement_cancellation_request_withdraw_from_dict = EntitlementCancellationRequestWithdraw.from_dict(entitlement_cancellation_request_withdraw_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


