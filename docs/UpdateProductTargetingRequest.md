# UpdateProductTargetingRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_aws_account_ids** | **List[str]** | BuyerAwsAccountIds is the complete allowlist of 12-digit AWS account IDs that can view and subscribe to a Limited-visibility AWS listing. It is required, and it replaces the current list: accounts not in it are removed, and an explicit empty array clears every account the seller added (AWS keeps its own operations accounts). Omitting the field is an error rather than a request to clear the list. | 

## Example

```python
from suger_sdk_python.models.update_product_targeting_request import UpdateProductTargetingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateProductTargetingRequest from a JSON string
update_product_targeting_request_instance = UpdateProductTargetingRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateProductTargetingRequest.to_json())

# convert the object into a dict
update_product_targeting_request_dict = update_product_targeting_request_instance.to_dict()
# create an instance of UpdateProductTargetingRequest from a dict
update_product_targeting_request_from_dict = UpdateProductTargetingRequest.from_dict(update_product_targeting_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


