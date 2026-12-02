# CosellPartnerContactMetrics


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_count** | **int** | AccountCount is the number of unique Salesforce accounts associated with this contact. This is len(Accounts) stored for efficient sorting/filtering. | [optional] 
**accounts** | [**List[AccountInfo]**](AccountInfo.md) | Accounts contains Salesforce accounts associated with this contact&#39;s referrals. Account IDs are extracted from referrals, names are fetched from Salesforce. | [optional] 
**closed_lost_count** | **int** | ClosedLostCount is the number of referrals with status CLOSED_LOST where this contact is assigned. | [optional] 
**closed_won_amount** | **Dict[str, float]** | ClosedWonAmount is the sum of deal values for CLOSED_WON referrals, grouped by currency. Format: {\&quot;USD\&quot;: 500000.00, \&quot;EUR\&quot;: 100000.00} | [optional] 
**closed_won_count** | **int** | ClosedWonCount is the number of referrals with status CLOSED_WON where this contact is assigned. | [optional] 
**engagement_time_series** | [**List[MonthlyEngagement]**](MonthlyEngagement.md) | EngagementTimeSeries contains monthly engagement metrics for the last 6 months. Pre-computed during the daily cron workflow for efficient API responses. Sorted chronologically by period (oldest to newest). | [optional] 
**inbound_referral_count** | **int** | InboundReferralCount is the number of inbound referrals (direction &#x3D; INBOUND) where this contact is assigned. | [optional] 
**industries** | **List[str]** | Industries contains unique standardized industry classifications for this contact. Values are normalized to AWS ACE industry picklist (28 values). Priority: CRM account industry &gt; referral industry (AWS/GCP only). | [optional] 
**last_active_time** | **str** | LastActiveTime is the most recent time this contact engaged in a co-sell referral: MAX(COALESCE(referral.external_creation_time, referral.creation_time)) across all of the contact&#39;s synced referrals, regardless of status. This is the contact-level roll-up of AccountInfo.LastReferralTime and drives the \&quot;Last Active\&quot; column on the Cloud Contacts table. nil for contacts with no synced referrals (e.g. Predicted contacts, which have no local referral activity). | [optional] 
**locations** | [**List[LocationWithRegion]**](LocationWithRegion.md) | Locations contains customer locations with their mapped sales regions. Extracted from referral customer addresses and mapped to sales territories. | [optional] 
**managed_domains** | **List[str]** | ManagedDomains contains the unique customer domains from referrals where this partner contact is assigned. Extracted from buyer company domains. | [optional] 
**opp_owners** | [**List[OppOwner]**](OppOwner.md) | OppOwners contains unique opportunity owners from the contact&#39;s associated accounts. Aggregated from opportunities across all accounts for quick display. Deduplicated by email and sorted by name. | [optional] 
**outbound_referral_count** | **int** | OutboundReferralCount is the number of outbound referrals (direction &#x3D; OUTBOUND) where this contact is assigned. | [optional] 
**pipeline** | **Dict[str, float]** | Pipeline is the sum of deal values for active (accepted) referrals, grouped by currency. Format: {\&quot;USD\&quot;: 150000.00, \&quot;CAD\&quot;: 25000.00} Includes only referrals that have been accepted by the partner. | [optional] 
**prediction_metrics** | [**CosellPartnerContactMetrics**](CosellPartnerContactMetrics.md) | PredictionMetrics contains global aggregated metrics used to support the prediction. ONLY populated for Predicted contacts to show \&quot;why this contact was suggested\&quot;. CRITICAL PRIVACY REQUIREMENT: Only contains data for domains that exist in target org&#39;s CRM. Data for domains the target org doesn&#39;t have in their CRM is NEVER included. Cleared when source changes to Referral (local metrics are available by then). | [optional] 
**source** | **str** | Source indicates how this partner contact was created and its lifecycle state. \&quot;Referral\&quot;: Contact with actual referral activity (created directly or transitioned from Predicted). \&quot;Predicted\&quot;: Contact suggested based on domain matching from another organization. Lifecycle: Predicted → Referral (when contact gets referral activity). | [optional] 
**success_rate** | **float** | SuccessRate is the win rate: (ClosedWonCount / [ClosedWonCount + ClosedLostCount]) × 100 nil if no closed referrals (ClosedWonCount + ClosedLostCount &#x3D;&#x3D; 0) Note: Rejected/Declined/Expired referrals are NOT included (they were never active) | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_partner_contact_metrics import CosellPartnerContactMetrics

# TODO update the JSON string below
json = "{}"
# create an instance of CosellPartnerContactMetrics from a JSON string
cosell_partner_contact_metrics_instance = CosellPartnerContactMetrics.from_json(json)
# print the JSON string representation of the object
print(CosellPartnerContactMetrics.to_json())

# convert the object into a dict
cosell_partner_contact_metrics_dict = cosell_partner_contact_metrics_instance.to_dict()
# create an instance of CosellPartnerContactMetrics from a dict
cosell_partner_contact_metrics_from_dict = CosellPartnerContactMetrics.from_dict(cosell_partner_contact_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


