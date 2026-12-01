# LibIdentityApiClient


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key_hash** | **str** |  | [optional] 
**creation_time** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**info** | **List[int]** |  | [optional] 
**last_update_time** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**provider** | **str** |  | [optional] 
**role** | **str** |  | [optional] 
**secret** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_identity_api_client import LibIdentityApiClient

# TODO update the JSON string below
json = "{}"
# create an instance of LibIdentityApiClient from a JSON string
lib_identity_api_client_instance = LibIdentityApiClient.from_json(json)
# print the JSON string representation of the object
print(LibIdentityApiClient.to_json())

# convert the object into a dict
lib_identity_api_client_dict = lib_identity_api_client_instance.to_dict()
# create an instance of LibIdentityApiClient from a dict
lib_identity_api_client_from_dict = LibIdentityApiClient.from_dict(lib_identity_api_client_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


