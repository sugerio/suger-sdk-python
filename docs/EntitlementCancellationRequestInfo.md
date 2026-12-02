# EntitlementCancellationRequestInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_client_token** | **str** | AwsClientToken is the UUID client token for idempotency. | [optional] 
**aws_reason_code** | **str** | AwsReasonCode is the cancellation reason code from AWS SDK. | [optional] 
**aws_reason_description** | **str** | AwsReasonDescription is the description of the cancellation reason. | [optional] 

## Example

```python
from suger_sdk_python.models.entitlement_cancellation_request_info import EntitlementCancellationRequestInfo

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementCancellationRequestInfo from a JSON string
entitlement_cancellation_request_info_instance = EntitlementCancellationRequestInfo.from_json(json)
# print the JSON string representation of the object
print(EntitlementCancellationRequestInfo.to_json())

# convert the object into a dict
entitlement_cancellation_request_info_dict = entitlement_cancellation_request_info_instance.to_dict()
# create an instance of EntitlementCancellationRequestInfo from a dict
entitlement_cancellation_request_info_from_dict = EntitlementCancellationRequestInfo.from_dict(entitlement_cancellation_request_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


