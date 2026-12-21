# OracleMarketplaceOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_additional_contacts** | [**List[OracleContact]**](OracleContact.md) | BuyerAdditionalContacts are the buyer&#39;s other contacts (buyerInformation.additionalContacts). | [optional] 
**buyer_company_name** | **str** | BuyerCompanyName is the buyer&#39;s company name (buyerInformation.companyName). | [optional] 
**buyer_primary_contact** | [**OracleContact**](OracleContact.md) | BuyerPrimaryContact is the buyer&#39;s primary contact (buyerInformation.primaryContact). | [optional] 
**buyer_tenancy_ocid** | **str** | BuyerTenancyOCID is the buyer&#39;s tenancy OCID (Offer.buyerCompartmentId), the dedup key for the buyer record. | [optional] 
**description** | **str** | Description is the offer description. | [optional] 
**display_name** | **str** | DisplayName is the offer display name. | [optional] 
**duration** | **str** | Duration is the ISO-8601 contract duration after the start date. On create any ISO-8601 designator is accepted (P1Y, P6M, P30D) and normalized to the day-based form Oracle requires (P365D); offers mirrored from Oracle carry Oracle&#39;s stored value. | [optional] 
**lifecycle_details** | **str** | LifecycleDetails is Oracle&#39;s free-text detail for the current state — on a FAILED_SEND offer it carries the rejection reason (e.g. DURATION_IS_INVALID, TIME_ACCEPT_BY_IS_INVALID, LISTING_IS_INVALID). | [optional] 
**lifecycle_state** | **str** | LifecycleState is the raw Oracle lifecycle state (e.g. ACTIVE). | [optional] 
**offer_id** | **str** | OfferID is the OCID of the private offer (Offer.id). | [optional] 
**offer_status** | **str** | OfferStatus is the raw Oracle offerStatus, preserved verbatim so a mapping correction is a re-sync, not a migration (e.g. DRAFT, PENDING_BUYER, ACCEPTED). | [optional] 
**pricing** | [**OracleOfferPricing**](OracleOfferPricing.md) | Pricing carries the offer&#39;s currency, total amount, and billing cycle. | [optional] 
**resolved_product_ids** | **List[str]** | ResolvedProductIDs are the Suger product IDs of all bundle listings that resolved to a synced product, so the full product set of a multi-listing deal stays queryable. The offer&#39;s primary ProductID is the first of these. | [optional] 
**resource_bundles** | [**List[OracleOfferResourceBundle]**](OracleOfferResourceBundle.md) | ResourceBundles are the offer&#39;s resource bundles, preserved verbatim. A multi-listing deal stays one offer record with the full bundle list. | [optional] 
**seller_additional_contacts** | [**List[OracleContact]**](OracleContact.md) | SellerAdditionalContacts are the seller&#39;s other contacts (sellerInformation.additionalContacts). | [optional] 
**seller_primary_contact** | [**OracleContact**](OracleContact.md) | SellerPrimaryContact is the seller&#39;s primary contact (sellerInformation.primaryContact). | [optional] 
**seller_tenancy_ocid** | **str** | SellerTenancyOCID is the seller&#39;s tenancy OCID (Offer.sellerCompartmentId). | [optional] 
**subscription_id** | **str** | SubscriptionID is the buyer&#39;s Universal Credits subscription reference. Reserved — empty in this engine; populated when billing scope lands. | [optional] 
**time_accept_by** | **datetime** | TimeAcceptBy is the deadline for the buyer to accept the offer. | [optional] 
**time_accepted** | **datetime** | TimeAccepted is when the buyer accepted; nil until accepted. | [optional] 
**time_end_date** | **datetime** | TimeEndDate is the requested contract end when the seller picks \&quot;end on a specific date\&quot;. Create-time input only: OCI has no end-date field, so it is converted to a day-based Duration relative to TimeStartDate (or to the creation time when billing starts on acceptance). Takes precedence over Duration when both are set. Not populated from Oracle on sync. | [optional] 
**time_offer_end** | **datetime** | TimeOfferEnd is when the accepted offer ends; nil until accepted. | [optional] 
**time_start_date** | **datetime** | TimeStartDate is when the accepted offer becomes active. Nil means billing starts on acceptance (the field is omitted from the OCI create request). | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_marketplace_offer import OracleMarketplaceOffer

# TODO update the JSON string below
json = "{}"
# create an instance of OracleMarketplaceOffer from a JSON string
oracle_marketplace_offer_instance = OracleMarketplaceOffer.from_json(json)
# print the JSON string representation of the object
print(OracleMarketplaceOffer.to_json())

# convert the object into a dict
oracle_marketplace_offer_dict = oracle_marketplace_offer_instance.to_dict()
# create an instance of OracleMarketplaceOffer from a dict
oracle_marketplace_offer_from_dict = OracleMarketplaceOffer.from_dict(oracle_marketplace_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


