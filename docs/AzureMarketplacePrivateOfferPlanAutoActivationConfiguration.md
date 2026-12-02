# AzureMarketplacePrivateOfferPlanAutoActivationConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**activation_date** | **str** | in format YYYY-MM-DD | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_private_offer_plan_auto_activation_configuration import AzureMarketplacePrivateOfferPlanAutoActivationConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplacePrivateOfferPlanAutoActivationConfiguration from a JSON string
azure_marketplace_private_offer_plan_auto_activation_configuration_instance = AzureMarketplacePrivateOfferPlanAutoActivationConfiguration.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplacePrivateOfferPlanAutoActivationConfiguration.to_json())

# convert the object into a dict
azure_marketplace_private_offer_plan_auto_activation_configuration_dict = azure_marketplace_private_offer_plan_auto_activation_configuration_instance.to_dict()
# create an instance of AzureMarketplacePrivateOfferPlanAutoActivationConfiguration from a dict
azure_marketplace_private_offer_plan_auto_activation_configuration_from_dict = AzureMarketplacePrivateOfferPlanAutoActivationConfiguration.from_dict(azure_marketplace_private_offer_plan_auto_activation_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


