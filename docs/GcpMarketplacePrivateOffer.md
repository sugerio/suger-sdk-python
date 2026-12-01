# GcpMarketplacePrivateOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_entitlement** | [**GcpMarketplaceEntitlement**](GcpMarketplaceEntitlement.md) |  | [optional] 
**agency_enabled** | **bool** |  | [optional] 
**agreement** | **str** | The resource name of agreement(entitlement) In format of \&quot;projects/{projectNumber}/agreements/{agreementId}\&quot; | [optional] 
**agreement_documents** | [**GcpMarketplaceAgreementDocument**](GcpMarketplaceAgreementDocument.md) |  | [optional] 
**cancel_time** | **datetime** |  | [optional] 
**customer_info** | [**GcpMarketplacePrivateOfferCustomerInfo**](GcpMarketplacePrivateOfferCustomerInfo.md) |  | [optional] 
**existing_offer_data** | [**GcpMarketplaceExistingOfferData**](GcpMarketplaceExistingOfferData.md) |  | [optional] 
**expire_time** | **datetime** |  | [optional] 
**features** | [**List[GcpMarketplaceProductFeatureValue]**](GcpMarketplaceProductFeatureValue.md) |  | [optional] 
**installment_timeline** | [**GcpMarketplacePrivateOfferInstallmentTimeline**](GcpMarketplacePrivateOfferInstallmentTimeline.md) |  | [optional] 
**lifecycle_state** | **str** | such as \&quot;PUBLISHED\&quot; | [optional] 
**metric_information** | [**GcpMarketplacePrivateOfferMetricInformation**](GcpMarketplacePrivateOfferMetricInformation.md) |  | [optional] 
**migration_metadata** | [**GcpMarketplacePrivateOfferMigrationMetadata**](GcpMarketplacePrivateOfferMigrationMetadata.md) |  | [optional] 
**name** | **str** | In format of \&quot;projects/{projectNumber}/services/{serviceName, such as service-name.endpoints.gcp-project-id.cloud.goog}/privateOffers/{privateOfferId}\&quot; | [optional] 
**offer_id** | **str** | GCP private offer ID | [optional] 
**offer_source** | **str** | such as \&quot;OFFER\&quot; or \&quot;RESOLD\&quot; (resold via channel partner) | [optional] 
**offer_state** | [**GcpMarketplacePrivateOfferState**](GcpMarketplacePrivateOfferState.md) |  | [optional] 
**offer_term** | [**GcpMarketplacePrivateOfferTerm**](GcpMarketplacePrivateOfferTerm.md) |  | [optional] 
**offer_title** | **str** | The offer title in the GCP Marketplace. | [optional] 
**offer_title_auto_generated** | **bool** |  | [optional] 
**payment_schedule** | [**PaymentScheduleType**](PaymentScheduleType.md) | such as \&quot;PREPAY\&quot; or \&quot;POSTPAY\&quot; | [optional] 
**policies** | [**GcpMarketplacePrivateOfferPolicies**](GcpMarketplacePrivateOfferPolicies.md) | The policies of the offer. | [optional] 
**price_model** | [**GcpMarketplacePrivateOfferPriceModel**](GcpMarketplacePrivateOfferPriceModel.md) | Nill if the offer has payment installments. | [optional] 
**price_model_type** | [**GcpMarketplacePrivateOfferPriceModelType**](GcpMarketplacePrivateOfferPriceModelType.md) |  | [optional] 
**private_offer_revenue_share** | [**GcpMarketplacePrivateOfferRevenueShare**](GcpMarketplacePrivateOfferRevenueShare.md) | Revenue share information for this private offer | [optional] 
**proration** | [**GcpMarketplaceOfferProration**](GcpMarketplaceOfferProration.md) | Proration controls whether GCP prorates the first installment on monthly-billed offers. When absent from the outbound payload GCP falls back to a plan-specific default, which for some commitment-discount plans is PRORATED and can surprise sellers (see CS-86474).  Send it explicitly on monthly, non-USAGE_DISCOUNT_ONLY offers. It is deliberately left unset — and dropped from the wire by omitempty — for non-monthly cadences and for USAGE_DISCOUNT_ONLY, where GCP has no prorated variant to ask for, and on an amendment that carries no policy of its own. resolveOutboundProration decides. | [optional] 
**provider_cancellation_internal_note** | **str** |  | [optional] 
**provider_info** | [**GcpMarketplacePrivateOfferProviderInfo**](GcpMarketplacePrivateOfferProviderInfo.md) |  | [optional] 
**provider_internal_note** | **str** |  | [optional] 
**provider_public_note** | **str** |  | [optional] 
**purchase_channel** | [**GcpMarketplacePurchaseChannel**](GcpMarketplacePurchaseChannel.md) |  | [optional] 
**purchase_time** | **datetime** |  | [optional] 
**replacement_metadata** | [**GcpMarketplacePrivateOfferReplacementMetadata**](GcpMarketplacePrivateOfferReplacementMetadata.md) |  | [optional] 
**reseller_info** | [**GcpMarketplaceResellerInfo**](GcpMarketplaceResellerInfo.md) | The info of the reseller who resold the offer and when OfferSource is \&quot;RESOLD\&quot;. | [optional] 
**service_level** | **str** | The Plan of the offer. | [optional] 
**update_time** | **datetime** |  | [optional] 
**use_legacy_partner_eula** | **bool** |  | [optional] 
**user_labels** | [**List[GcpMarketplaceUserLabel]**](GcpMarketplaceUserLabel.md) | UserLabels are the key/value labels GCP attaches to the offer. Archiving an offer in the Producer Portal adds \&quot;cloudmarketplace.googleapis.com/archive\&quot;: \&quot;true\&quot;. This must stay an array of objects: it was typed []string, which made every archived offer&#39;s payload fail to unmarshal and silently stop syncing (PE-12366). | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_private_offer import GcpMarketplacePrivateOffer

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplacePrivateOffer from a JSON string
gcp_marketplace_private_offer_instance = GcpMarketplacePrivateOffer.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplacePrivateOffer.to_json())

# convert the object into a dict
gcp_marketplace_private_offer_dict = gcp_marketplace_private_offer_instance.to_dict()
# create an instance of GcpMarketplacePrivateOffer from a dict
gcp_marketplace_private_offer_from_dict = GcpMarketplacePrivateOffer.from_dict(gcp_marketplace_private_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


