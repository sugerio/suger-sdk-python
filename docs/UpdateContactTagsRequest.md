# UpdateContactTagsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tags** | **List[str]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.update_contact_tags_request import UpdateContactTagsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateContactTagsRequest from a JSON string
update_contact_tags_request_instance = UpdateContactTagsRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateContactTagsRequest.to_json())

# convert the object into a dict
update_contact_tags_request_dict = update_contact_tags_request_instance.to_dict()
# create an instance of UpdateContactTagsRequest from a dict
update_contact_tags_request_from_dict = UpdateContactTagsRequest.from_dict(update_contact_tags_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


