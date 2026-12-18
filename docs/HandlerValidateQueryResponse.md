# HandlerValidateQueryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**error_type** | **str** |  | [optional] 
**matched_record_count** | **int** |  | [optional] 
**valid** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.handler_validate_query_response import HandlerValidateQueryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of HandlerValidateQueryResponse from a JSON string
handler_validate_query_response_instance = HandlerValidateQueryResponse.from_json(json)
# print the JSON string representation of the object
print(HandlerValidateQueryResponse.to_json())

# convert the object into a dict
handler_validate_query_response_dict = handler_validate_query_response_instance.to_dict()
# create an instance of HandlerValidateQueryResponse from a dict
handler_validate_query_response_from_dict = HandlerValidateQueryResponse.from_dict(handler_validate_query_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


