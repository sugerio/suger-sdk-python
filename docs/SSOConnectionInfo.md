# SSOConnectionInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** | When the connection was created | [optional] 
**enabled** | **bool** | Whether the connection is enabled | [optional] 
**id** | **str** | The Auth0 connection ID | [optional] 
**metadata** | **Dict[str, object]** | Additional metadata about the connection | [optional] 
**name** | **str** | The connection name | [optional] 
**strategy** | **str** | The connection strategy (samlp, oidc, etc.) | [optional] 

## Example

```python
from suger_sdk_python.models.sso_connection_info import SSOConnectionInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SSOConnectionInfo from a JSON string
sso_connection_info_instance = SSOConnectionInfo.from_json(json)
# print the JSON string representation of the object
print(SSOConnectionInfo.to_json())

# convert the object into a dict
sso_connection_info_dict = sso_connection_info_instance.to_dict()
# create an instance of SSOConnectionInfo from a dict
sso_connection_info_from_dict = SSOConnectionInfo.from_dict(sso_connection_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


