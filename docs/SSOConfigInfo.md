# SSOConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth0_organization_id** | **str** | The Auth0 organization ID mapped to this Suger organization | [optional] 
**auth0_organization_name** | **str** | The Auth0 organization name | [optional] 
**connections** | [**List[SSOConnectionInfo]**](SSOConnectionInfo.md) | List of SSO connections configured for this organization | [optional] 
**last_configured_at** | **datetime** | When SSO was last configured | [optional] 
**last_configured_by** | **str** | User ID who last configured SSO | [optional] 
**max_connections** | **int** | Maximum number of connections allowed (default 2) | [optional] 
**self_service_profile_id** | **str** | The self-service profile ID used for ticket creation | [optional] 

## Example

```python
from suger_sdk_python.models.sso_config_info import SSOConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SSOConfigInfo from a JSON string
sso_config_info_instance = SSOConfigInfo.from_json(json)
# print the JSON string representation of the object
print(SSOConfigInfo.to_json())

# convert the object into a dict
sso_config_info_dict = sso_config_info_instance.to_dict()
# create an instance of SSOConfigInfo from a dict
sso_config_info_from_dict = SSOConfigInfo.from_dict(sso_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


