# AwsBuyerContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_name** | **str** |  | [optional] 
**country_code** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**first_name** | **str** |  | [optional] 
**last_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_buyer_contact import AwsBuyerContact

# TODO update the JSON string below
json = "{}"
# create an instance of AwsBuyerContact from a JSON string
aws_buyer_contact_instance = AwsBuyerContact.from_json(json)
# print the JSON string representation of the object
print(AwsBuyerContact.to_json())

# convert the object into a dict
aws_buyer_contact_dict = aws_buyer_contact_instance.to_dict()
# create an instance of AwsBuyerContact from a dict
aws_buyer_contact_from_dict = AwsBuyerContact.from_dict(aws_buyer_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


