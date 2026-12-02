# EntitlementCancellationRequestInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description is the description of the cancellation reason. | [optional] 
**reason_code** | **str** | ReasonCode is the cancellation reason code from AWS SDK. | [optional] 

## Example

```python
from suger_sdk_python.models.entitlement_cancellation_request_input import EntitlementCancellationRequestInput

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementCancellationRequestInput from a JSON string
entitlement_cancellation_request_input_instance = EntitlementCancellationRequestInput.from_json(json)
# print the JSON string representation of the object
print(EntitlementCancellationRequestInput.to_json())

# convert the object into a dict
entitlement_cancellation_request_input_dict = entitlement_cancellation_request_input_instance.to_dict()
# create an instance of EntitlementCancellationRequestInput from a dict
entitlement_cancellation_request_input_from_dict = EntitlementCancellationRequestInput.from_dict(entitlement_cancellation_request_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


