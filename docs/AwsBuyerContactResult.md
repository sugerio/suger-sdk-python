# AwsBuyerContactResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checked_at** | **datetime** | CheckedAt is when the successful AWS answer was obtained; it is required on saved results. | 
**contact** | [**AwsBuyerContact**](AwsBuyerContact.md) | Contact is nil when nothing was shared. An incomplete non-nil object is still shared. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_buyer_contact_result import AwsBuyerContactResult

# TODO update the JSON string below
json = "{}"
# create an instance of AwsBuyerContactResult from a JSON string
aws_buyer_contact_result_instance = AwsBuyerContactResult.from_json(json)
# print the JSON string representation of the object
print(AwsBuyerContactResult.to_json())

# convert the object into a dict
aws_buyer_contact_result_dict = aws_buyer_contact_result_instance.to_dict()
# create an instance of AwsBuyerContactResult from a dict
aws_buyer_contact_result_from_dict = AwsBuyerContactResult.from_dict(aws_buyer_contact_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


