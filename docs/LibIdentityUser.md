# LibIdentityUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**creation_time** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**first_name** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**last_login_time** | **str** | ISO-8601 timestamp of the user&#39;s most recent authenticated request, or null if the user has never authenticated since the column was introduced. Throttled to one write per 5 minutes per user, so it tracks session starts rather than individual API calls. | [optional] 
**last_name** | **str** |  | [optional] 
**last_update_time** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_identity_user import LibIdentityUser

# TODO update the JSON string below
json = "{}"
# create an instance of LibIdentityUser from a JSON string
lib_identity_user_instance = LibIdentityUser.from_json(json)
# print the JSON string representation of the object
print(LibIdentityUser.to_json())

# convert the object into a dict
lib_identity_user_dict = lib_identity_user_instance.to_dict()
# create an instance of LibIdentityUser from a dict
lib_identity_user_from_dict = LibIdentityUser.from_dict(lib_identity_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


