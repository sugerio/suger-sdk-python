# HandlerValidateQueryRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**record_query** | **str** |  | 
**record_type** | **str** |  | 

## Example

```python
from suger_sdk_python.models.handler_validate_query_request import HandlerValidateQueryRequest

# TODO update the JSON string below
json = "{}"
# create an instance of HandlerValidateQueryRequest from a JSON string
handler_validate_query_request_instance = HandlerValidateQueryRequest.from_json(json)
# print the JSON string representation of the object
print(HandlerValidateQueryRequest.to_json())

# convert the object into a dict
handler_validate_query_request_dict = handler_validate_query_request_instance.to_dict()
# create an instance of HandlerValidateQueryRequest from a dict
handler_validate_query_request_from_dict = HandlerValidateQueryRequest.from_dict(handler_validate_query_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


