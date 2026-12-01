# StructsCosellPairConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ace_hubspot** | [**StructsCosellAceHubspotConfigInfo**](StructsCosellAceHubspotConfigInfo.md) |  | [optional] 
**ace_salesforce** | [**StructsCosellAceSalesforceConfigInfo**](StructsCosellAceSalesforceConfigInfo.md) |  | [optional] 
**ace_salesforce_v2** | [**Dict[str, StructsCosellAceSalesforceConfigInfo]**](StructsCosellAceSalesforceConfigInfo.md) |  | [optional] 
**azure_hubspot** | [**StructsCosellMicrosoftHubspotConfigInfo**](StructsCosellMicrosoftHubspotConfigInfo.md) |  | [optional] 
**azure_salesforce** | [**StructsCosellMicrosoftSalesforceConfigInfo**](StructsCosellMicrosoftSalesforceConfigInfo.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_pair_config_info import StructsCosellPairConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellPairConfigInfo from a JSON string
structs_cosell_pair_config_info_instance = StructsCosellPairConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellPairConfigInfo.to_json())

# convert the object into a dict
structs_cosell_pair_config_info_dict = structs_cosell_pair_config_info_instance.to_dict()
# create an instance of StructsCosellPairConfigInfo from a dict
structs_cosell_pair_config_info_from_dict = StructsCosellPairConfigInfo.from_dict(structs_cosell_pair_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


