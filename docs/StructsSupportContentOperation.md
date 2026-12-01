# StructsSupportContentOperation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_code** | **str** |  | [optional] 
**state** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_support_content_operation import StructsSupportContentOperation

# TODO update the JSON string below
json = "{}"
# create an instance of StructsSupportContentOperation from a JSON string
structs_support_content_operation_instance = StructsSupportContentOperation.from_json(json)
# print the JSON string representation of the object
print(StructsSupportContentOperation.to_json())

# convert the object into a dict
structs_support_content_operation_dict = structs_support_content_operation_instance.to_dict()
# create an instance of StructsSupportContentOperation from a dict
structs_support_content_operation_from_dict = StructsSupportContentOperation.from_dict(structs_support_content_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


