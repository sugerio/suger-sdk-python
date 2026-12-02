# AzureMarketplaceResaleEnabledOfferAuthorization


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_schema** | **str** |  | [optional] 
**authorization_status** | [**AzureMarketplaceResaleEnabledOfferAuthorizationStatus**](AzureMarketplaceResaleEnabledOfferAuthorizationStatus.md) |  | [optional] 
**customer_markets** | **List[str]** | ISO 3166 country codes, lowercase, 2-3 letters each (price-and-availability-market shape). | [optional] 
**id** | **str** | in format of \&quot;resale-enabled-offer-authorization/&lt;durable-id&gt;\&quot;; assigned by Microsoft on create. | [optional] 
**product** | **str** | in format of \&quot;product/&lt;product-durable-id&gt;\&quot; | [optional] 
**product_publisher_id** | **str** |  | [optional] 
**resale_partner_id** | **str** |  | [optional] 
**resource_name** | **str** |  | [optional] 
**suger_configure_job_id** | **str** | Suger-only (never sent): configure jobId of the in-flight create or revoke. | [optional] 
**validations** | [**List[AzureMarketplaceValidation]**](AzureMarketplaceValidation.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_resale_enabled_offer_authorization import AzureMarketplaceResaleEnabledOfferAuthorization

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplaceResaleEnabledOfferAuthorization from a JSON string
azure_marketplace_resale_enabled_offer_authorization_instance = AzureMarketplaceResaleEnabledOfferAuthorization.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplaceResaleEnabledOfferAuthorization.to_json())

# convert the object into a dict
azure_marketplace_resale_enabled_offer_authorization_dict = azure_marketplace_resale_enabled_offer_authorization_instance.to_dict()
# create an instance of AzureMarketplaceResaleEnabledOfferAuthorization from a dict
azure_marketplace_resale_enabled_offer_authorization_from_dict = AzureMarketplaceResaleEnabledOfferAuthorization.from_dict(azure_marketplace_resale_enabled_offer_authorization_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


