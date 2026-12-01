# TypesReceiverAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alias** | **str** | Represents the alias of the partner account receiving the Engagement Invitation, making it easier to identify and track the recipient in reports or logs. Type: String Length Constraints: Minimum length of 0. Maximum length of 80. Pattern: ^[\\p{L}\\p{N}\\p{P}\\p{Z}]+$ Required: No | [optional] 
**aws_account_id** | **str** | Indicates the AWS account ID of the partner who received the Engagement Invitation. This is a unique identifier for managing engagements with specific AWS accounts. Type: String Pattern: ^[0-9]{12}$ Required: Yes | [optional] 

## Example

```python
from suger_sdk_python.models.types_receiver_account import TypesReceiverAccount

# TODO update the JSON string below
json = "{}"
# create an instance of TypesReceiverAccount from a JSON string
types_receiver_account_instance = TypesReceiverAccount.from_json(json)
# print the JSON string representation of the object
print(TypesReceiverAccount.to_json())

# convert the object into a dict
types_receiver_account_dict = types_receiver_account_instance.to_dict()
# create an instance of TypesReceiverAccount from a dict
types_receiver_account_from_dict = TypesReceiverAccount.from_dict(types_receiver_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


