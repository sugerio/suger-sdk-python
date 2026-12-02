# SnowflakeMarketplaceOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_end_time** | **datetime** |  | [optional] 
**access_start_date_preference** | **str** |  | [optional] 
**access_start_time** | **datetime** |  | [optional] 
**additional_information** | **str** |  | [optional] 
**attachments** | [**List[SnowflakeMarketplaceOfferAttachment]**](SnowflakeMarketplaceOfferAttachment.md) | Attachments are the PDF files the consumer can download while viewing the private offer (offer manifest &#x60;attachments&#x60;). Snowflake allows up to 5 per offer, 5 MB each; they are uploaded to the listing stage under offers/&lt;offer_name&gt;/attachments/. | [optional] 
**comment** | **str** |  | [optional] 
**contract_duration_months** | **int** |  | [optional] 
**contract_type** | **str** |  | [optional] 
**contract_value** | **str** |  | [optional] 
**discount** | **float** |  | [optional] 
**display_name** | **str** |  | [optional] 
**expiration_time** | **datetime** |  | [optional] 
**invoice_start_date_preference** | **str** | invoice start date preference: FIRST_DAY_NEXT_MONTH, OFFER_ACCEPTED_DATE | [optional] 
**invoice_start_time** | **datetime** |  | [optional] 
**is_default** | **bool** |  | [optional] 
**name** | **str** |  | [optional] 
**payment_terms** | [**SnowflakeMarketplaceOfferPaymentTerms**](SnowflakeMarketplaceOfferPaymentTerms.md) |  | [optional] 
**pricing_plan_details** | [**SnowflakeMarketplaceOfferPricingPlanDetails**](SnowflakeMarketplaceOfferPricingPlanDetails.md) | The overrides for the one time offer. It doesn&#39;t have pricing plan name | [optional] 
**pricing_plan_name** | **str** |  | [optional] 
**provider_usage_charges** | [**List[SnowflakeProviderUsageCharge]**](SnowflakeProviderUsageCharge.md) | ProviderUsageCharges is the Connected App billable-event catalog, snapshotted from the referenced pricing plan at offer build time so the metering reporter can map usage dimensions to event names. Not part of the offer manifest. | [optional] 
**sales_motion** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**state_updated_on** | **datetime** |  | [optional] 
**target_consumer** | **str** |  | [optional] 
**terms_of_service** | [**SnowflakeMarketplaceOfferTermsOfService**](SnowflakeMarketplaceOfferTermsOfService.md) | terms of service: {\&quot;type\&quot;:\&quot;DEFAULT\&quot;} | [optional] 
**updated_on** | **datetime** |  | [optional] 
**version** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_marketplace_offer import SnowflakeMarketplaceOffer

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeMarketplaceOffer from a JSON string
snowflake_marketplace_offer_instance = SnowflakeMarketplaceOffer.from_json(json)
# print the JSON string representation of the object
print(SnowflakeMarketplaceOffer.to_json())

# convert the object into a dict
snowflake_marketplace_offer_dict = snowflake_marketplace_offer_instance.to_dict()
# create an instance of SnowflakeMarketplaceOffer from a dict
snowflake_marketplace_offer_from_dict = SnowflakeMarketplaceOffer.from_dict(snowflake_marketplace_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


