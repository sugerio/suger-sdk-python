# OfferInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**additional_eula_urls** | **List[str]** | The URL of the additional EULA files. Only applicable when EulaType &#x3D; CUSTOM. The additional EULA files will be attached to the EULA file in the EulaUrl, and form a single EULA file. | [optional] 
**additional_reseller_eula_urls** | **List[str]** | The URL of the additional reseller EULA files. Only applicable when ResellerEulaType &#x3D; CUSTOM. | [optional] 
**attach_eula_type** | [**EulaType**](EulaType.md) | Attach the standard EULA file to the CUSTOM EULA file. Only applicable when EulaType &#x3D; CUSTOM | [optional] 
**auto_renew** | **bool** | Is this offer Auto Renew enabled. Coarse/back-compat flag, derivable from AwsRenewalTerm !&#x3D; nil. | [optional] 
**aws_agreement_duration** | **str** | Aws private subscription offer Usage duration. ISO8601 format. P300D means the contract Usage start date At acceptance, and with duration 300 days. | [optional] 
**aws_channel_partner** | [**AwsChannelPartner**](AwsChannelPartner.md) | The AWS channel partner (reseller), only applicable for AWS Marketplace CPPO_OUT or CPPO offers. | [optional] 
**aws_cppo_event_detail** | [**AwsMarketplaceEventBridgeEventDetail**](AwsMarketplaceEventBridgeEventDetail.md) | AWS EventBridge Event, only applicable for AWS Marketplace CPPO offers. | [optional] 
**aws_cppo_opportunity** | [**AwsMarketplaceCppoOpportunity**](AwsMarketplaceCppoOpportunity.md) | AWS CPPO Opportunity, only applicable for AWS Marketplace CPPO_OUT or CPPO_IN offers. | [optional] 
**aws_machine_learning_contract_duration** | **int** | For AWS machine learning contract private offer only. The contract duration of the offer in months. | [optional] 
**aws_markup_percentage** | **float** | AWS private reseller offer using markup percentage. 10.0 represent 10% partner margin. | [optional] 
**aws_net_payment_term** | [**AwsMarketplaceNetPaymentTerm**](AwsMarketplaceNetPaymentTerm.md) | AwsNetPaymentTerm is the buyer term for purchase records and the maximum for resale authorizations. Downstream offers store only their buyer term; revenue stores only the accepted buyer term, while the linked authorization retains its maximum. | [optional] 
**aws_offer_set_id** | **str** | For AWS Offer Set feature. If this offer is linked to an offer set, save the OfferSet ID in this field. An offer set is a collection of offers that can be shared with a customer. | [optional] 
**aws_renewal_term** | [**AwsRenewalTerm**](AwsRenewalTerm.md) | Pre-authorized auto-renewal (PAR) config for AWS Contract offers — the seller&#39;s proposed renewal template, fixed at offer creation (data-model Entity 1). nil &#x3D; no renewal term. | [optional] 
**aws_resale_authorization_id** | **str** | AWS ResaleAuthorizationId(CPPO_IN offer id) for CPPO offers of the reseller. | [optional] 
**azure_original_plan** | [**AzureMarketplacePriceAndAvailabilityPrivateOfferPlan**](AzureMarketplacePriceAndAvailabilityPrivateOfferPlan.md) | The origin pricing of Azure plan. Only applicable for Azure Marketplace plans. | [optional] 
**azure_plan_software_reservations** | [**List[AzureMarketplacePriceAndAvailabilitySoftwareReservation]**](AzureMarketplacePriceAndAvailabilitySoftwareReservation.md) | All software reservation billing term options from the Azure plan (e.g., monthly, 1-year, 3-year with different discounts). Only applicable for Azure Marketplace VM offers with software reservations. | [optional] 
**azure_private_offer** | [**AzureMarketplacePrivateOffer**](AzureMarketplacePrivateOffer.md) | The private offer for Azure Marketplace. Only applicable for Azure Marketplace private offers. | [optional] 
**azure_product_variant** | [**AzureProductVariant**](AzureProductVariant.md) | For Azure marketplace only. | [optional] 
**azure_resale_enabled_offer_authorization** | [**AzureMarketplaceResaleEnabledOfferAuthorization**](AzureMarketplaceResaleEnabledOfferAuthorization.md) | The resale-enabled offer authorization for Azure Marketplace: set when this Partner_AZURE + OfferType_CPPO_OUT offer is a publisher&#39;s standing grant to a resale partner rather than a private offer. Mutually exclusive with AzurePrivateOffer — the Azure offer routes, validation, workflows and sync all branch on this being non-nil. See partner/azure/marketplace_resale_authorization.go for the design note. | [optional] 
**azure_vm_image_sku_ids** | **List[str]** | VM image SKU ids associated with this VM plan (gen1/gen2/arm64 variants). Azure billing reports each customer&#39;s deployment as one of these skuId values in the CMA PlanId, so revenue matching uses this list to resolve a suffixed PlanId back to the base plan&#39;s offer. Only applicable for Azure Marketplace VM default offers. | [optional] 
**billable_dimensions** | [**List[BillableDimension]**](BillableDimension.md) | Usage based metering dimensions based on Billable Metrics, managed by Suger only. | [optional] 
**billing_cycle** | [**BillingCycle**](BillingCycle.md) | Billing Cycle for the offer. | [optional] 
**billing_interval_in_months** | **int** | Billing interval in months for the offer. | [optional] 
**buyer_aws_account_ids** | **List[str]** | The buyers&#39; AWS Account IDs of this offer. | [optional] 
**buyer_azure_tenants** | [**List[AzureAudience]**](AzureAudience.md) | The buyers&#39; Azure tenants of this offer. | [optional] 
**buyer_country_codes** | **List[str]** | The buyer region availability of this AWS private offer, as ISO 3166-1 alpha-2 country codes. When set, the buyer can only accept the offer from one of these countries. Empty means no region restriction. Not applicable to CPPO_OUT (resale authorization) offers. | [optional] 
**commit_amount** | **float** | The amount that the buyer has committed to pay, before discount if applicable. It can be monthly commitment or total commitment. When you create a GCP private offer or reseller private offer plan without paymentInstallments, set this to the flat fee (or commitment) for one billing period of gcpPaymentRecurrence, in USD: it is the only field sent to GCP, and a fee left only on commits[].rate is rejected. On an offer read back from GCP Marketplace this same field is the total over the offer term, not the per-period fee. Elsewhere it is for display or analysis and not used for billing. | [optional] 
**commit_billing_interval_in_months** | **int** | Deprecated: Use BillingIntervalInMonths instead. | [optional] 
**commits** | [**List[CommitDimension]**](CommitDimension.md) | Recurring flat fee for the offer, managed by cloud marketplaces or Suger. | [optional] 
**currency** | **str** | The currency code of the offer. ISO 4217 format. GCP Marketplace private offers are USD only; any other value is rejected. | [optional] 
**delivery_method** | [**OfferDeliveryMethod**](OfferDeliveryMethod.md) | The public/private delivery method of the offer, derived from OfferType at persistence time (see DeriveOfferDeliveryMethod). This is the user-facing rename of Visibility; both carry the same value and Visibility is retained for backwards compatibility. | [optional] 
**dimensions** | [**List[MeteringDimension]**](MeteringDimension.md) | Usage based metering dimensions defined on cloud marketplaces, managed by Cloud marketplaces only. | [optional] 
**discount_group_applications** | [**List[OfferDiscountGroupApplication]**](OfferDiscountGroupApplication.md) | Discount groups applied to this offer&#39;s metering dimensions (Dimension Tagging &amp; Discount Groups). Suger-managed: retained across marketplace sync. The slice order is the precedence (first match wins). This is an audit/re-render/re-resolve record — the submitted prices live in Dimensions[].Rate (AWS/Azure) / GcpSkuDiscounts (GCP). | [optional] 
**discount_percentage** | **float** | The discount percentage off the original price. For example, 20 means 20% off. 0 means no discount. Absent if it was never set; a saved 0 is returned as 0. It can be discount off the commitment amount or discount off the usage price. | [optional] 
**docusign_envelope_ids** | **Dict[str, str]** | The Docusign envelope IDs generated for the offer. The key is the contact ID, the value is the Docusign envelope ID. | [optional] 
**eula_merge_order** | **List[int]** | The merge order of the EULA files. Only applicable when EulaType &#x3D; CUSTOM. Elements are the original index of the EULA files in the index they should be transferred to, where original indexes are: AttachEulaType is index 0, EulaUrl is index 1, additionalEulaUrls is index 2 onwards. | [optional] 
**eula_type** | [**EulaType**](EulaType.md) |  | [optional] 
**eula_url** | **str** |  | [optional] 
**gcp_coterm_alignment** | [**StructsGcpMarketplaceCotermAlignment**](StructsGcpMarketplaceCotermAlignment.md) | GcpCotermAlignment controls the end-time relationship between a GCP Marketplace replacement offer and the offer it replaces. ALIGN_END_TIME inherits the replaced offer&#39;s end time (coterming); COTERM_ALIGNMENT_UNSPECIFIED (the default) lets the provider set an explicit end time. Only applicable to GCP Marketplace replacement offers. | [optional] 
**gcp_customer_info** | [**GcpMarketplacePrivateOfferCustomerInfo**](GcpMarketplacePrivateOfferCustomerInfo.md) | Only required when creating GCP Marketplace private offer. | [optional] 
**gcp_duration** | **int** | The duration of the offer in months. Only required when creating GCP Marketplace private offer. | [optional] 
**gcp_features** | [**List[GcpMarketplaceProductFeatureValue]**](GcpMarketplaceProductFeatureValue.md) | Optional when creating GCP Marketplace private offer. Custom feature values to set for the private offer. Each feature name must exist in the product&#39;s feature list. The feature list is available at product.Info.GcpProduct.ListingSpec.PurchaseSpec.Features. | [optional] 
**gcp_max_renewal_times** | **int** | Optional when creating a GCP Marketplace private offer with AutoRenew enabled. The number of times the customer can renew the offer after its first term. The first term plus every renewal cannot exceed 84 months (7 years), so a 12-month term renews at most 6 times. 0 (unset) means 1 renewal. Ignored when AutoRenew is false, and for CUSTOM_PERIOD (installment) offers, which cannot renew. | [optional] 
**gcp_metrics** | [**List[GcpMarketplaceProductMeteringMetric]**](GcpMarketplaceProductMeteringMetric.md) | Only applicable for GCP Marketplace Offers (the default or private offer) | [optional] 
**gcp_offer_data_source** | [**StructsGcpOfferDataSource**](StructsGcpOfferDataSource.md) | GcpOfferDataSource records which channel CREATED this offer — the Commerce Producer SDK (API) or gcp-chrome (CHROME) — and is what cancel/extend route on. Only the SDK create path sets it; sync never claims ownership of an offer it merely discovered, and an offer predating the SDK path carries no value (treated as CHROME). | [optional] 
**gcp_offer_deal_type** | [**GcpMarketplaceOfferDealType**](GcpMarketplaceOfferDealType.md) | Optional when creating GCP Marketplace private offer and replacement offer. | [optional] 
**gcp_offer_end_time_exclusive** | **datetime** | GcpOfferEndTimeExclusive is a server-owned presentation boundary for the matching GCP resource: EndTime for a retained exclusive checkpoint, or one UTC calendar day after a duration-derived inclusive EndTime from SDK readback. It never changes a term or entitlement end. Create and draft requests cannot set it. | [optional] 
**gcp_payment_recurrence** | [**StructsGcpMarketplacePaymentRecurrence**](StructsGcpMarketplacePaymentRecurrence.md) | GcpPaymentRecurrence is the billing cadence selected by the provider when creating a GCP Marketplace private offer or amendment/replacement offer. One of MONTHLY_PERIOD, QUARTERLY_PERIOD, YEARLY_PERIOD, or CUSTOM_PERIOD. CUSTOM_PERIOD is the only value that pairs with PaymentInstallments; the other three denote GCP-managed billing on that cadence within the offer term.  This field is authoritative on submission: GcpPaymentSchedule is derived from it server-side, and ValidateGcpPaymentRecurrenceAndInstallments enforces the installments↔recurrence invariant before any payload reaches GCP. | [optional] 
**gcp_payment_schedule** | [**PaymentScheduleType**](PaymentScheduleType.md) | GcpPaymentSchedule was previously set by the GCP private offer creation/amendment forms (PREPAY / POSTPAY). The forms now expose GcpPaymentRecurrence instead, and the marketplace service derives this field server-side from (GcpPaymentRecurrence, GcpPlans, GcpUsagePlanPriceModel) before sending the offer to GCP. The field is retained because downstream readers (pkg/etl, pkg/structs/gcp_util, pkg/structs/rds_db_util, and the legacy PREPAY/POSTPAY branching in partner/gcp/marketplace_private_offer.go) still consume it. TODO: It will be deprecated in the future and replaced by PaymentSchedule. | [optional] 
**gcp_plans** | [**List[GcpMarketplaceProductPurchaseOptionSpec]**](GcpMarketplaceProductPurchaseOptionSpec.md) | Only applicable for GCP Marketplace | [optional] 
**gcp_private_offer** | [**GcpMarketplacePrivateOffer**](GcpMarketplacePrivateOffer.md) | The private offer for GCP Marketplace. Only applicable for GCP Marketplace private offers. | [optional] 
**gcp_provider_info** | [**GcpMarketplacePrivateOfferProviderInfo**](GcpMarketplacePrivateOfferProviderInfo.md) | Only required when creating GCP Marketplace private offer. | [optional] 
**gcp_provider_internal_note** | **str** | Optional when creating GCP Marketplace private offer. The internal note for the seller/ISV. It is only visible to the seller/ISV. | [optional] 
**gcp_provider_public_note** | **str** | Optional when creating GCP Marketplace private offer. By default, it is the same as offer name. The public note for the buyer. It is visible to the buyer. | [optional] 
**gcp_reseller_private_offer_plan** | [**GcpMarketplaceResellerPrivateOfferPlan**](GcpMarketplaceResellerPrivateOfferPlan.md) |  | [optional] 
**gcp_sku_discounts** | [**List[GcpOfferSkuDiscount]**](GcpOfferSkuDiscount.md) | GcpSkuDiscounts contains per-metric discount percentages for GCP POSTPAY offers. Each entry specifies a discount for a specific usage metric identified by its metricId (from the plan&#39;s priceInfo.usageFees). For PREPAY offers, use PaymentInstallment.SkuDiscounts instead. | [optional] 
**gcp_sow_agreement_document** | [**GcpAgreementDocument**](GcpAgreementDocument.md) | Optional when creating GCP Marketplace private offer for professional services. | [optional] 
**gcp_usage_plan_price_model** | [**GcpMarketplaceUsagePlanPriceModel**](GcpMarketplaceUsagePlanPriceModel.md) | Only applicable for GCP Marketplace with Usage plan. Not appliable for Subscription plan. | [optional] 
**grace_period_in_days** | **int** | The grace period in days for the offer. This is the number of days during which invoices remain in draft status, for reviewing. This filed can be overridden at the entitlement level. | [optional] 
**is_metering_overage_commit** | **bool** | Whether the usage metering will only be charged for the amount that exceeds the committed amount. e.g. the buyer has committed $100, and the usage is $120, - if true, the buyer will be charged for the usage at $20, and the commit at $100. - if false, the buyer will be charged for the usage at $120, and the commit at $100. | [optional] 
**net_terms_in_days** | **int** | The net terms in days for the offer. This is the number of days the buyer has to pay the invoice. This filed can be overridden at the entitlement level. | [optional] 
**oracle_offer** | [**OracleMarketplaceOffer**](OracleMarketplaceOffer.md) | The private offer for Oracle Cloud Marketplace. Only applicable for Oracle Marketplace private offers. | [optional] 
**payment_installments** | [**List[PaymentInstallment]**](PaymentInstallment.md) | For flexible payment schedule, managed by cloud marketplaces or Suger. | [optional] 
**payment_schedule** | [**PaymentScheduleType**](PaymentScheduleType.md) | The payment schedule for the offer. PREPAY means the buyer pays before the service is provided. POSTPAY means the buyer pays after the service is provided. | [optional] 
**pdf_url** | **str** | Not needed when creating stripe offer This URL points to the PDF version of the offer. | [optional] 
**private_offer_url** | **str** | The URL of the private offer sent to buyers to accept. Only applicable for private offer. | [optional] 
**prorated_billing** | **bool** | Prorated billing for the offer. If true, the billing is prorated based on the start date and end date. If false, the billing is not prorated. This filed can be overridden at the entitlement level. | [optional] 
**refund_cancellation_policy** | **str** |  | [optional] 
**reseller_attach_eula_type** | [**EulaType**](EulaType.md) | Attach the standard EULA file to the CUSTOM EULA file. Only applicable when EulaType &#x3D; CUSTOM | [optional] 
**reseller_eula_type** | [**EulaType**](EulaType.md) | The type of the reseller EULA. Only applicable for CPPO offers. | [optional] 
**reseller_eula_url** | **str** |  | [optional] 
**seller_notes** | **str** |  | [optional] 
**snowflake_offer** | [**SnowflakeMarketplaceOffer**](SnowflakeMarketplaceOffer.md) | The private offer for Snowflake marketplace. Only applicable for Snowflake Marketplace offers. | [optional] 
**start_time** | **datetime** | Optional when creating AWS or GCP Marketplace private offer on the contract product. The future start time of the offer if it is not started on the acceptance. | [optional] 
**tax_ids** | **List[str]** | Tax ids for the offer, used to calculate the tax amount for the offer. This field can be overridden at the entitlement level. | [optional] 
**trial_config** | [**TrialConfig**](TrialConfig.md) | The offer for Direct. Only applicable for Direct offers. It is used in Stripe, Adyen, and other direct payment providers. The trial configuration for the offer. | [optional] 
**usage_billing_interval_in_months** | **int** | Deprecated: Use BillingIntervalInMonths instead. | [optional] 
**visibility** | **str** | The public/private origin of the offer, derived from OfferType at persistence time (see DeriveOfferVisibility): PUBLIC for the marketplace default/free-trial listing offer, PRIVATE for negotiated private offers. | [optional] 

## Example

```python
from suger_sdk_python.models.offer_info import OfferInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OfferInfo from a JSON string
offer_info_instance = OfferInfo.from_json(json)
# print the JSON string representation of the object
print(OfferInfo.to_json())

# convert the object into a dict
offer_info_dict = offer_info_instance.to_dict()
# create an instance of OfferInfo from a dict
offer_info_from_dict = OfferInfo.from_dict(offer_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


