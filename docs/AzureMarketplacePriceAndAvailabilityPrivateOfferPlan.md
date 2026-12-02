# AzureMarketplacePriceAndAvailabilityPrivateOfferPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_schema** | **str** |  | [optional] 
**auto_activation** | **bool** | Requests that Azure activate the SaaS subscription automatically when the customer purchases the private offer. Defined on the 2026-07-01(-preview1)+ pricing schema, which every outbound plan resource is created on. omitempty keeps the field out of payloads that must not carry it: VM software reservations and container system-meter plans, which price no SaaS subscription for Azure to activate. | [optional] 
**auto_activation_configuration** | [**AzureMarketplacePrivateOfferPlanAutoActivationConfiguration**](AzureMarketplacePrivateOfferPlanAutoActivationConfiguration.md) | When the subscription activates and billing starts, for a single-click purchase offer (private-offer plan schema 2026-09-01+). Absent: at purchase (\&quot;Immediate start\&quot;). Set: on activationDate, which Partner Center requires to be after the offer&#39;s expiry date and at most one year ahead (\&quot;Future start date\&quot;). Only sent on a plan that requests auto-activation under single-click purchase; dropped elsewhere. | [optional] 
**external_id** | **str** | The azure plan external ID (e.g., the plan slug visible in the marketplace URL). | [optional] 
**id** | **str** |  | [optional] 
**lifecycle_state** | [**AzureMarketplaceResourceLifecycleState**](AzureMarketplaceResourceLifecycleState.md) |  | [optional] 
**offer_pricing_type** | [**AzureMarketplaceOfferPricingType**](AzureMarketplaceOfferPricingType.md) | default \&quot;editExistingOfferPricingOnly\&quot; | [optional] 
**plan** | **str** |  | [optional] 
**plan_name** | **str** | The azure plan friendly name, from the Azure Marketplace. | [optional] 
**pricing** | [**AzureMarketplacePriceAndAvailabilityPrivateOfferPrice**](AzureMarketplacePriceAndAvailabilityPrivateOfferPrice.md) |  | [optional] 
**product** | **str** |  | [optional] 
**resource_name** | **str** |  | [optional] 
**software_reservation** | [**AzureMarketplacePriceAndAvailabilityPrivateOfferPlanSoftwareReservation**](AzureMarketplacePriceAndAvailabilityPrivateOfferPlanSoftwareReservation.md) |  | [optional] 
**sub_type** | **str** | The plan subType for AzureApplication-type products (e.g., \&quot;solution-template\&quot;, \&quot;managed-application\&quot;). Preserved from the AzureProductVariant.SubType during product sync. | [optional] 
**validations** | [**List[AzureMarketplaceValidation]**](AzureMarketplaceValidation.md) |  | [optional] 
**visibility** | **str** | default \&quot;visible\&quot; | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_price_and_availability_private_offer_plan import AzureMarketplacePriceAndAvailabilityPrivateOfferPlan

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplacePriceAndAvailabilityPrivateOfferPlan from a JSON string
azure_marketplace_price_and_availability_private_offer_plan_instance = AzureMarketplacePriceAndAvailabilityPrivateOfferPlan.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplacePriceAndAvailabilityPrivateOfferPlan.to_json())

# convert the object into a dict
azure_marketplace_price_and_availability_private_offer_plan_dict = azure_marketplace_price_and_availability_private_offer_plan_instance.to_dict()
# create an instance of AzureMarketplacePriceAndAvailabilityPrivateOfferPlan from a dict
azure_marketplace_price_and_availability_private_offer_plan_from_dict = AzureMarketplacePriceAndAvailabilityPrivateOfferPlan.from_dict(azure_marketplace_price_and_availability_private_offer_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


