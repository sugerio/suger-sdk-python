# AzureMarketplacePrivateOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_schema** | **str** |  | [optional] 
**accept_by** | **str** | in format YYYY-MM-DD | [optional] 
**acceptance_links** | [**List[AzureMarketplacePrivateOfferAcceptanceLink]**](AzureMarketplacePrivateOfferAcceptanceLink.md) |  | [optional] 
**beneficiaries** | [**List[AzureMarketplacePrivateOfferBeneficiary]**](AzureMarketplacePrivateOfferBeneficiary.md) |  | [optional] 
**customer_contract_renewal** | **bool** | If true, it is a renewal offer for an existing customer. | [optional] 
**customer_notification_contacts** | **List[str]** | Up to 5 customer email addresses Microsoft notifies about the private offer (private-offer schema 2026-09-01+). Read back from Azure; Suger does not set it. | [optional] 
**e_tag** | **str** |  | [optional] 
**end** | **str** | in format YYYY-MM-DD | [optional] 
**id** | **str** | in format of \&quot;private-offer/private-offer-durable-id\&quot; | [optional] 
**last_modified** | **datetime** | in format YYYY-MM-DD | [optional] 
**name** | **str** |  | [optional] 
**notification_contacts** | **List[str]** | array of email addresses of the users to be notified of any changes in the private offer status. | [optional] 
**offer_pricing_type** | [**AzureMarketplaceOfferPricingType**](AzureMarketplaceOfferPricingType.md) |  | [optional] 
**partners** | [**List[AzureMarketplacePrivateOfferPartner]**](AzureMarketplacePrivateOfferPartner.md) |  | [optional] 
**prepared_by** | **str** |  | [optional] 
**pricing** | [**List[AzureMarketplacePrivateOfferPricing]**](AzureMarketplacePrivateOfferPricing.md) | Up to 10 pricing entries are allowed. | [optional] 
**private_offer_type** | [**AzureMarketplacePrivateOfferType**](AzureMarketplacePrivateOfferType.md) |  | [optional] 
**resource_name** | **str** |  | [optional] 
**single_click_purchase_enabled** | **bool** | Microsoft&#39;s single-click purchase (private-offer schema 2026-09-01+): the customer accepts and buys in one step in the Azure Portal, and the subscription auto-activates and starts billing at purchase or on the plan&#39;s activationDate. Under it the offer has a variable start and no start or end date, and its acceptBy is the purchase deadline. Always sent, explicitly false when off: Partner Center defaults it on for new private offers and the API&#39;s default when the field is omitted is not documented. | [optional] 
**start** | **str** | NOTE: Azure private offer dates are date-only (YYYY-MM-DD), NOT date-time. Azure requires Start to be the first day of a month and End to be the last day of a month. Do NOT add format:\&quot;date-time\&quot; tag — it causes the TS SDK (orval useDates:true) to generate Date type, which then gets serialized as \&quot;2027-04-30T00:00:00.000Z\&quot; and breaks Go backend validation that parses with time.Parse(\&quot;2006-01-02\&quot;, ...). | [optional] 
**state** | [**AzureMarketplacePrivateOfferState**](AzureMarketplacePrivateOfferState.md) |  | [optional] 
**sub_state** | [**AzureMarketplacePrivateOfferSubState**](AzureMarketplacePrivateOfferSubState.md) |  | [optional] 
**terms_and_conditions_doc_sas_url** | **str** | Only applicable to private offers with privateOfferType &#x3D; customerPromotion || cspPromotion | [optional] 
**terms_and_conditions_docs** | [**List[AzureMarketplacePrivateOfferTermsDoc]**](AzureMarketplacePrivateOfferTermsDoc.md) | Only applicable to private offers with privateOfferType &#x3D; multipartyPromotionOriginator || multipartyPromotionChannelPartner | [optional] 
**upgraded_from** | [**AzureMarketplacePrivateOfferPromotionReference**](AzureMarketplacePrivateOfferPromotionReference.md) |  | [optional] 
**validations** | [**List[AzureMarketplaceValidation]**](AzureMarketplaceValidation.md) |  | [optional] 
**variable_start_date** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_private_offer import AzureMarketplacePrivateOffer

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplacePrivateOffer from a JSON string
azure_marketplace_private_offer_instance = AzureMarketplacePrivateOffer.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplacePrivateOffer.to_json())

# convert the object into a dict
azure_marketplace_private_offer_dict = azure_marketplace_private_offer_instance.to_dict()
# create an instance of AzureMarketplacePrivateOffer from a dict
azure_marketplace_private_offer_from_dict = AzureMarketplacePrivateOffer.from_dict(azure_marketplace_private_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


