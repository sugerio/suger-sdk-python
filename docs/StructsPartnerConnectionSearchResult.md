# StructsPartnerConnectionSearchResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_account_id** | **str** | AwsAccountId is the AWS account ID of the partner. | [optional] 
**id** | **str** | ID is the unique identifier for the partner connection. | [optional] 
**name** | **str** | Name is the display name of the partner. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_partner_connection_search_result import StructsPartnerConnectionSearchResult

# TODO update the JSON string below
json = "{}"
# create an instance of StructsPartnerConnectionSearchResult from a JSON string
structs_partner_connection_search_result_instance = StructsPartnerConnectionSearchResult.from_json(json)
# print the JSON string representation of the object
print(StructsPartnerConnectionSearchResult.to_json())

# convert the object into a dict
structs_partner_connection_search_result_dict = structs_partner_connection_search_result_instance.to_dict()
# create an instance of StructsPartnerConnectionSearchResult from a dict
structs_partner_connection_search_result_from_dict = StructsPartnerConnectionSearchResult.from_dict(structs_partner_connection_search_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


