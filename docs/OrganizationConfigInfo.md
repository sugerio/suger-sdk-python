# OrganizationConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ai_config** | [**AIConfig**](AIConfig.md) | AIConfig is the org-level AI routing policy (an ordered allow-list of AI integrations + the Suger-fallback gate). nil means \&quot;use safe defaults\&quot;: no provider restriction, Suger fallback enabled. Readers must go through AIConfig.AllowsSugerFallback() to honour the nil-means-baseline default safely. | [optional] 
**auth0_organization_id** | **str** | Auth0 Organization ID when using Auth0 Organizations (new SSO configuration) | [optional] 
**auth_provider** | [**AuthProvider**](AuthProvider.md) | Authentication provider. e.g., Auth0 | [optional] 
**enable_product_whitelist** | **bool** | Enable the product whitelist for the organization. | [optional] 
**enable_reseller** | **bool** | Whether to enable reseller (CPPO-in) UI for the organization. When false (default), all \&quot;As Reseller\&quot; toggles, \&quot;Show Resale\&quot; toggles for CPPO-in products, and the \&quot;Received\&quot; tab on the Resale page are hidden. When true, the organization can act as a reseller and create CPPO-in offers. | [optional] 
**enable_salesforce_aws_field_mapping_v2** | **bool** | Whether to use new filler filed mapping | [optional] 
**enable_suger_hook_trigger** | **bool** | Whether to enable Suger hook trigger | [optional] 
**product_whitelist** | **List[str]** | The product whitelist for the organization. | [optional] 

## Example

```python
from suger_sdk_python.models.organization_config_info import OrganizationConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OrganizationConfigInfo from a JSON string
organization_config_info_instance = OrganizationConfigInfo.from_json(json)
# print the JSON string representation of the object
print(OrganizationConfigInfo.to_json())

# convert the object into a dict
organization_config_info_dict = organization_config_info_instance.to_dict()
# create an instance of OrganizationConfigInfo from a dict
organization_config_info_from_dict = OrganizationConfigInfo.from_dict(organization_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


