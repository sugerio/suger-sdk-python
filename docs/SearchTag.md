# SearchTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | API key for programmatic access (e.g., \&quot;partner\&quot;, \&quot;start_date\&quot;) | [optional] 
**title** | **str** | Display title (e.g., \&quot;Partner\&quot;, \&quot;Start Date\&quot;) | [optional] 
**type** | [**SearchTagType**](SearchTagType.md) | Strongly-typed tag type | [optional] 
**value** | **object** | Actual value (string, number, date, etc.) | [optional] 

## Example

```python
from suger_sdk_python.models.search_tag import SearchTag

# TODO update the JSON string below
json = "{}"
# create an instance of SearchTag from a JSON string
search_tag_instance = SearchTag.from_json(json)
# print the JSON string representation of the object
print(SearchTag.to_json())

# convert the object into a dict
search_tag_dict = search_tag_instance.to_dict()
# create an instance of SearchTag from a dict
search_tag_from_dict = SearchTag.from_dict(search_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


