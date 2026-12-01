# CreateBillingRefundRequestsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | [optional] 
**items** | [**List[CreateBillingRefundRequestItem]**](CreateBillingRefundRequestItem.md) |  | 
**reason_code** | [**BillingRefundReasonCode**](BillingRefundReasonCode.md) |  | 

## Example

```python
from suger_sdk_python.models.create_billing_refund_requests_request import CreateBillingRefundRequestsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateBillingRefundRequestsRequest from a JSON string
create_billing_refund_requests_request_instance = CreateBillingRefundRequestsRequest.from_json(json)
# print the JSON string representation of the object
print(CreateBillingRefundRequestsRequest.to_json())

# convert the object into a dict
create_billing_refund_requests_request_dict = create_billing_refund_requests_request_instance.to_dict()
# create an instance of CreateBillingRefundRequestsRequest from a dict
create_billing_refund_requests_request_from_dict = CreateBillingRefundRequestsRequest.from_dict(create_billing_refund_requests_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


