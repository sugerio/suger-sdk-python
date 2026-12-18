# WorkloadMetaInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ace_apn_crm_unique_identifier** | **str** | The linked ACE ApnCrmUniqueIdentifier of the private offer if available. | [optional] 
**approval_info** | [**ApprovalInfo**](ApprovalInfo.md) | The approval information for the offer, tracking submission, approval/decline status and decision dates. | [optional] 
**aws_cppo_acknowledgments** | **List[object]** | The acknowledgments the seller gave for an AWS CPPO_OUT, one per country whose program asks for them; each item is that country&#39;s variant. Fours requires the BR entry with both acknowledgments true to create an AWS Brazil 2P Distributor authorization. A draft can be saved without them. AWS has no fields for these acknowledgments. Fours keeps them in metaInfo and does not send them to AWS. For example, [{\&quot;country\&quot;: \&quot;BR\&quot;, \&quot;sellerTermsAccepted\&quot;: true, \&quot;withholdingTaxAcknowledged\&quot;: true}]. | [optional] 
**aws_renewal_adjusted_uplift** | [**AwsRenewalAdjustedUplift**](AwsRenewalAdjustedUplift.md) | Applicable for AWS Marketplace pre-authorized renewals (PAR). Records the seller&#39;s finalized in-range uplift for the next renewal, set when an adjust-uplift succeeds. Stored on MetaInfo (not Info) so it survives every sync — sync rebuilds Info from the agreement/offer but leaves MetaInfo intact. AdjustedBy records who applied it (audit); the UI surfaces only the percentage. | [optional] 
**aws_saas_product_dimensions** | [**List[AwsProductDimension]**](AwsProductDimension.md) | The AWS SaaS product dimensions. Applicable for AWS SaaS products only. This is used to save price info when creating AWS SaaS product. | [optional] 
**azure_billing_account_id** | **str** | The Azure billing account ID of the buyer for this entitlement. It is populated when syncing Azure private offers or subscriptions. | [optional] 
**azure_original_offer_id_for_upgrade** | **str** | Original offer ID for Azure Upgrade | [optional] 
**backfill_links** | **Dict[str, str]** | BackfillLinks holds the links the Salesforce offer sync has yet to write, already resolved: keyed by the lookup field on Suger__Offer__c, valued by the 18-character record ID that belongs in it, e.g. {\&quot;Suger__Invoice__c\&quot;: \&quot;a0Y...\&quot;}. The sync writes each field the value beside it and resolves no setting of its own, so a later settings change cannot re-target an offer that is already linked. Once Salesforce accepts the record the sync removes the entry: the field is Salesforce&#39;s from then on, so an edit made there is not reverted.  Server-owned: the offer bulk link adds entries and the offer sync removes them. The three lookups that already have a slot above (Suger__Opportunity__c, Suger__QuoteLookup__c, Suger__Account__c) are never mirrored here, so every destination field has exactly one source. Offers created from Salesforce never need an entry: the Salesforce app writes their lookup directly. | [optional] 
**base_agreement_id** | **str** | Applicable for AWS Marketplace only, when the IsAgreementBasedOffer is true. | [optional] 
**base_entitlement_external_id** | **str** | The externalId of the entitlement this offer amends (the ID the marketplace assigns, not the Suger entitlement ID): an AWS agreement based offer, an Azure upgrade offer or a GCP replacement offer. A private offer field mapping can set it so the Salesforce app skips the entitlement picker. | [optional] 
**bulk_link_synced_at** | **datetime** | BulkLinkSyncedAt is transient and never stored. The bulk-link sync sets it only on the copy of MetaInfo it writes into Suger__Offer__c.Suger__Offer_Meta_Info__c. Setting the Opportunity there makes the Salesforce app send that copy back through the metaInfo PATCH; the marker lets Suger recognise the echo, apply only the opportunity from it, and skip the notification and re-sync a user&#39;s edit would get. Every Suger writer drops it. | [optional] 
**buyer_commit_quantities** | **Dict[str, int]** | Buyer-supplied per-commit quantities used when accepting a ConfigurableUpfront AWS offer. Keyed by commit dimension key. Only set on offers where at least one commit allows buyer quantity configuration. Consumed by the chromedp accept flow to fill AWS&#39;s Unit configuration inputs before clicking Accept. Offer-scoped: it stays on the offer as the accept-time record and is stripped from entitlement transfer by CleanForTransfer. | [optional] 
**buyer_ids** | **List[str]** | The Suger buyer IDs of the private offer if available. | [optional] 
**chargebee_subscription_id** | **str** | The Chargebee subscription ID of the private offer if available. | [optional] 
**contacts** | [**List[Contact]**](Contact.md) | The contacts of the offer to notify if any updates. | [optional] 
**cosell_referral_id** | **str** | The ID of the Suger co-sell referral this offer is linked to, set when the offer is linked to a co-sell (channel deal registration). | [optional] 
**cppo_in_offer_id** | **str** | The Suger CPPO_IN offer ID. | [optional] 
**cppo_offer_id** | **str** | The Suger CPPO offer ID. Reseller to end buyer | [optional] 
**cppo_out_offer_id** | **str** | The Suger CPPO_OUT offer ID. ISV to reseller | [optional] 
**create_retry_attempts** | **int** | CreateRetryAttempts counts the delayed create retries scheduled for this offer after its immediate retries were exhausted with a retryable failure. Set by the server, at most 5; when the last one also fails, the offer is marked CREATE_FAILED. Currently written only for GCP offers. | [optional] 
**created_by_email** | **str** | The email address of the user who created the offer. This field is immutable after creation. Especially useful for offers created from Salesforce/HubSpot integrations where the creator may not have a Suger account yet. | [optional] 
**created_by_source** | [**CreatedBySource**](CreatedBySource.md) | The source system that created the offer (CONSOLE, SALESFORCE, HUBSPOT, API). This field is immutable after creation, auto-detected from the authentication context. | [optional] 
**custom_meta_info** | **Dict[str, str]** | The custom meta info of the offer can be updated by seller via API or console. | [optional] 
**discount** | **float** | Discount is the private offer&#39;s uniform discount percentage relative to the product&#39;s public/list price, in 0-100 (e.g. 20 means the negotiated per-dimension rate is 20% off list), matching the Azure / GCP / DiscountGroup convention. AWS-only: unlike Azure percentage / GCP offers, AWS stores only absolute rates, so Suger persists this percentage so a later product list-price change can be re-applied to the private offer as listRate*(1-Discount/100). Set by the caller in the create-offer or updateMetaInfo request (or a backfill script); nil when unset (offer is skipped by discount propagation). A future per-dimension discount map can be added alongside this field, falling back to it. | [optional] 
**dynamics365_opportunity_id** | **str** | Microsoft Dynamics 365 opportunity GUID (lowercased, no braces) linked to this offer. Persisted into workload_offer.meta_info JSONB; filtered by the dynamics365OpportunityId query parameter on the offer/entitlement list endpoints. Additive to SalesforceOpportunityId / HubspotDealId — an offer may carry any combination of the three. | [optional] 
**enable_test_usage_metering** | **bool** | If enabled, Suger will test metering the usage for this entitlement hourly. | [optional] 
**entitlement_cancellation_schedule** | [**CancellationSchedule**](CancellationSchedule.md) | The cancellation schedule for the entitlement, or nil if it has none. | [optional] 
**error_messages** | **List[str]** | The error messages when the offer is invalid or offer related tasks failed. This is the raw error messages from the offer related tasks. | [optional] 
**gcp_billing_account_id** | **str** | The GCP billing account ID of the buyer for this entitlement. It is populated when syncing GCP Marketplace entitlements. | [optional] 
**hubspot_deal_id** | **str** | Hubsport deal ID of the private offer if available. | [optional] 
**internal_note** | **str** | The Internal note of the private offer. It is only visible to the seller/ISV, not visible to the buyer. Up to MaxInternalNoteLength characters. | [optional] 
**is_agreement_based_offer** | **bool** | Applicable for AWS Marketplace only, If this offer is agreement based offer. | [optional] 
**is_azure_upgrade_offer** | **bool** | If this offer is an Azure upgrade offer. | [optional] 
**is_gross_revenue_full_sync** | **bool** | Whether the gross revenue is fully synced for the entitlement. | [optional] 
**is_renewal_offer** | **bool** | Applicable for AWS Marketplace only. If this offer is renewal offer of existing agreement. The existing agreement can be within or outside AWS Marketplace. AWS may audit and verify your offer is a renewal. If AWS is unable to verify your offer, then AWS may revoke the offer and entitlements from your customer. Ignored for an agreement-based offer (isAgreementBasedOffer with a baseAgreementId): it never sends a renewal declaration to AWS, because the offer already names the agreement it replaces. | [optional] 
**is_replacement_offer** | **bool** | If this offer is a GCP replacement offer. Applicable for GCP Marketplace replacement offer only. | [optional] 
**last_modified_by** | [**LastModifiedBy**](LastModifiedBy.md) | The user who last modified the product/offer/buyer/contact. | [optional] 
**next_create_retry_at** | **datetime** | NextCreateRetryAt is when the next delayed create retry is due. It is set only while the offer is PENDING_CREATE with a retry scheduled, and is what distinguishes \&quot;still retrying\&quot; from a fresh submit; it is cleared once the offer is created, gives up, or the retry is abandoned. Best-effort: a retry that stops unexpectedly can leave it stale. | [optional] 
**notifications** | [**List[NotificationEvent]**](NotificationEvent.md) | The notifications of the offer if any updates. In most cases, it is to notify contacts/buyers when the offer is pending acceptance. | [optional] 
**offer_accept_date** | **datetime** | The date when the offer is accepted by the buyer. Only available when the private offer has been accepted. | [optional] 
**offer_creation_success_date** | **datetime** | The datetime when the offer was successfully created on the partner&#39;s marketplace (AWS, Azure, GCP, etc). | [optional] 
**orb_applied_credit_ledger_entries** | **Dict[str, float]** | Map of Orb credit ledger entry ID -&gt; applied dollar amount, used to dedup usage-driven credit decrements already mirrored into the entitlement term credit (Orb credit netting). Written via targeted jsonb_set on the orbAppliedCreditLedgerEntries.{entryId} sub-key only — never full meta_info replace (cross-service JSONB rule). UpdateEntitlementMetaInfo retains it from the current row for the same reason: losing a key re-applies that decrement and double-credits the buyer, silently under-reporting usage to the cloud marketplace. | [optional] 
**original_eula_info** | [**OriginalEulaInfo**](OriginalEulaInfo.md) | Original EULA info of the offer. It is used to store the original EULA info of the offer. used for clone offer. | [optional] 
**override_duplicate_active_offer_same_product** | **bool** | OverrideDuplicateActiveOfferSameProduct signals that the seller has been warned about an existing active offer on the same (billing account, product) pair and wants to proceed with a second concurrent offer anyway. Suger&#39;s pre-flight guardrail (checkExistingActiveOffers in partner/gcp) rejects a second same-product offer by default because GCP&#39;s default Procurement API path rejects it with PRIVATE_OFFER_MUST_AMEND_EXISTING_OFFER at publish time. GCP&#39;s April 2025 \&quot;multiple concurrent orders\&quot; announcement made the second offer legitimate for some SaaS products (business-unit-specific subscriptions), so the seller must be able to override the guardrail after confirming the intent. Applicable for GCP Marketplace private offer only. | [optional] 
**prettified_error_messages** | **List[str]** | The prettified ErrorMessages. Using AI to make it more readable and understandable. The prettified error messages will be used for the offer related UI display. | [optional] 
**renewal_offer_type** | [**AwsRenewalOfferType**](AwsRenewalOfferType.md) | Applicable for AWS Marketplace only, required when the IsRenewalOffer is true. Ignored for an agreement-based offer, like IsRenewalOffer. | [optional] 
**replaced_offer_end_time** | **datetime** | The end time of the replaced offer. Applicable for GCP Marketplace replacement offer only. | [optional] 
**replaced_offer_payment_recurrence** | **str** | The payment recurrence of the replaced (base) offer, captured when the replacement draft is saved. The draft edit page rebuilds the allowed payment-recurrence options from it, since that page navigates without an entitlement and cannot re-derive the base cadence. Applicable for GCP Marketplace replacement offer only. | [optional] 
**replaced_offer_resource_name** | **str** | The resource name of the GCP Marketplace offer that this offer is replacing. In format of \&quot;projects/{gcpProjectNumber}/services/{productServiceName}/privateOffers/{privateOfferId}\&quot; Applicable for GCP Marketplace replacement offer only. | [optional] 
**replaced_reseller_private_offer_plan** | **str** | The resource name of the GCP marketplace reseller private offer plan that this offer is replacing. In format of \&quot;resellerPrivateOfferPlans/{resellerOfferPrivatePlanId}\&quot; | [optional] 
**replaced_standard_offer_resource_name** | **str** | The resource name of the GCP Marketplace standard (list-price) offer that this private offer is replacing. In format of \&quot;projects/{project}/[locations/global/]services/{productServiceName}/standardOffers/{standardOfferId}\&quot; Kept separate from ReplacedOfferResourceName, which is private-offer-only. | [optional] 
**reseller_ids** | **List[str]** | The reseller IDs (in the identity.buyer table) associated with this offer. Only applicable for CPPO_OUT &amp; CPPO offers. | [optional] 
**salesforce_account_id** | **str** | The Salesforce account ID directly linked to the private offer if available. Lets a user associate an offer with a Salesforce Account without going through an opportunity. Surfaced alongside opportunity-linked offers in the Salesforce app&#39;s account insights panel (AccountController.getActiveAndAcceptedOffersForAccount). | [optional] 
**salesforce_entitlement_url** | **str** | The Salesforce entitlement URL | [optional] 
**salesforce_opportunity_id** | **str** | The Salesforce opportunity ID of the private offer if available. | [optional] 
**salesforce_quote_id** | **str** | The Salesforce Quote ID of the private offer if available. | [optional] 
**source_offer_cancel_after_publish_at** | **datetime** | SourceOfferCancelAfterPublishAt is the time the source-offer cancellation was last attempted. | [optional] 
**source_offer_cancel_after_publish_error** | **str** | SourceOfferCancelAfterPublishError is the error/skip reason recorded when the source-offer cancellation did not succeed. Internal audit field. | [optional] 
**source_offer_cancel_after_publish_status** | **str** | SourceOfferCancelAfterPublishStatus tracks the outcome of the source-offer cancellation triggered after this offer reached PENDING_ACCEPTANCE: \&quot;\&quot; (not attempted), \&quot;PENDING\&quot;, \&quot;SENT\&quot;, \&quot;SKIPPED\&quot; or \&quot;FAILED\&quot;. Internal audit field; not shown to buyers. | [optional] 
**source_offer_id_to_cancel_after_publish** | **str** | SourceOfferIdToCancelAfterPublish is the Suger offer ID of the source GCP private offer that should be cancelled once this (cloned) offer reaches PENDING_ACCEPTANCE. Set by the console clone flow; consumed by the GCP create-response sync. Applicable for GCP Marketplace clone-and-cancel offers only. | [optional] 
**superseded_by_offers** | [**List[OfferReference]**](OfferReference.md) | The ACCEPTED Azure offers whose upgradedFrom points at this offer, newest first: the amendments that replaced it. Azure&#39;s upgradedFrom is held only by the amendment, so the Azure offer sync copies it here and an offer page can show \&quot;Superseded By\&quot; without searching every offer. Server-owned: only the sync writes it, through a write scoped to this key, and the metaInfo PATCH keeps the stored value. | [optional] 
**test_usage_metering_end_time** | **datetime** | The test usage metering end time. It is used for test usage metering only. Required if EnableTestUsageMetering is true. | [optional] 
**update_message** | **str** | The message to notify when the offer is updated. | [optional] 
**warning_messages** | **List[str]** | Warning messages for non-blocking issues that were auto-fixed. For example, deal type auto-fix when Native Renewal eligibility criteria are not met. | [optional] 

## Example

```python
from suger_sdk_python.models.workload_meta_info import WorkloadMetaInfo

# TODO update the JSON string below
json = "{}"
# create an instance of WorkloadMetaInfo from a JSON string
workload_meta_info_instance = WorkloadMetaInfo.from_json(json)
# print the JSON string representation of the object
print(WorkloadMetaInfo.to_json())

# convert the object into a dict
workload_meta_info_dict = workload_meta_info_instance.to_dict()
# create an instance of WorkloadMetaInfo from a dict
workload_meta_info_from_dict = WorkloadMetaInfo.from_dict(workload_meta_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


