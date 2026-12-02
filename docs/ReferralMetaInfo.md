# ReferralMetaInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**archived_at** | **datetime** | ArchivedAt is the time when the referral was deleted. It is set to indicate that the referral has been archived; otherwise, the referral is considered active. | [optional] 
**auto_accepted_at** | **datetime** | AutoAcceptedAt is when Suger&#39;s AWS/Azure auto-accept sent the accept for this inbound referral: ACE took the accept and it was saved (AWS; AWS completes it asynchronously), or the outbound sync carrying it to Microsoft started (Azure). It records that the accept was sent, not that the partner has confirmed it. Written only by the auto-accept path, never from a request body; the first accept wins and nothing clears it on purpose. Nil means the referral was not auto-accepted — with one known gap: other metaInfo writers save the whole struct they read, so one that read the row just before this was written and saves just after drops it. | [optional] 
**auto_connected_managed_account** | **bool** | AutoConnectedManagedAccount is true when Suger&#39;s Auto Share auto-picked the Microsoft Managed Account for this referral&#39;s customer (vs CRM-mapped or user-selected). Azure-only. Set at submission time and never cleared. | [optional] 
**aws_invite_partner_requests** | [**List[SendEngagementInvitationRequest]**](SendEngagementInvitationRequest.md) | AwsInvitePartnerRequests stores the list of partners to invite when creating this referral. Each entry is passed to SendEngagementInvitation() after engagement creation completes. This field is never cleared — it serves as a permanent record of invitation intent and allows retry via the standalone SendEngagementInvitation endpoint. Max 9 partners per opportunity (AWS API limit). | [optional] 
**aws_score_synced_at** | **datetime** | AwsScoreSyncedAt is when inbound sync last saw AWS&#39;s quality score change. | [optional] 
**azure_deal_reg_is_eligible** | **bool** | AzureDealRegIsEligible indicates whether the referral is eligible for Azure deal registration. This is pre-computed by a daily cron workflow and cached here. | [optional] 
**created_by_email** | **str** | The email address of the user who created the referral. This field is immutable after creation. Especially useful for referrals created from Salesforce/HubSpot integrations where the creator may not have a Suger account yet. | [optional] 
**created_by_oauth_app_name** | **str** | The display name of the org OAuth app that created the referral, when one did. This field is immutable after creation. | [optional] 
**created_by_oauth_client_id** | **str** | The client ID of the org OAuth app that created the referral, when one did (an API or MCP client). CreatedByEmail is then the person who created that app, who is responsible for what it does. This field is immutable after creation. | [optional] 
**created_by_source** | [**CreatedBySource**](CreatedBySource.md) | The source system that created the referral (CONSOLE, SALESFORCE, HUBSPOT, API). This field is immutable after creation, auto-detected from the authentication context. | [optional] 
**creation_failure_message** | **str** |  | [optional] 
**creation_status** | **str** |  | [optional] 
**crm_contact_sync_failures** | [**List[CrmContactSyncFailure]**](CrmContactSyncFailure.md) | CrmContactSyncFailures lists the AWS or Azure contacts that the co-sell contact sync could not add to the org&#39;s CRM, one entry per contact and CRM. The contact sync rewrites its CRM&#39;s entries on every run, so a contact that a later run adds drops out. A pointer, so that an empty list is still written (and clears the key through the &#x60;||&#x60; merge); nil means \&quot;no update\&quot;. | [optional] 
**crm_opportunity_id** | **str** |  | [optional] 
**crm_partner** | **str** |  | [optional] 
**hubspot_deal_id** | **str** |  | [optional] 
**is_testing** | **bool** | IsTesting is a flag to indicate if the referral is for testing purpose. E.g., customer doing a POC without a real ACE connection. | [optional] 
**last_sync_message** | **str** |  | [optional] 
**last_sync_status** | **str** |  | [optional] 
**last_sync_time** | **datetime** |  | [optional] 
**partner_ops** | [**CosellAgentReferralState**](CosellAgentReferralState.md) | PartnerOps is the Co-sell Agent&#39;s state for this referral: the proposal waiting for a person, the outcome to show, and what was done. Written only through MergeCosellReferralPartnerOps, which patches this key alone. | [optional] 
**partner_ops_runs** | [**List[CosellAgentRun]**](CosellAgentRun.md) | PartnerOpsRuns is the Co-sell Agent&#39;s last CosellAgentRunsKept attempts on this referral, oldest first. Written only through UpdateCosellAgentHistory, together with PartnerOps. | [optional] 
**pre_check_cross_cloud_conflict** | [**PreCheckCrossCloudConflictInfo**](PreCheckCrossCloudConflictInfo.md) | PreCheckCrossCloudConflict is set when the cross-cloud conflict pre-check skipped a stage transition on this referral because an accepted offer for the same deal already exists in another cloud marketplace. Never cleared automatically — the team reviews and acts on the referral manually. | [optional] 
**predicted_quality_score** | [**StructsPredictedQualityScoreSnapshot**](StructsPredictedQualityScoreSnapshot.md) | PredictedQualityScore is the predicted AWS opportunity quality score snapshot (PE-11127), computed by a daily cron workflow (PE-11716) once AWS has assigned its own score, so the two can be compared. | [optional] 
**salesforce_referral_id** | **str** |  | [optional] 
**sync_disabled** | **bool** |  | [optional] 
**update_failure_message** | **str** |  | [optional] 
**update_status** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.referral_meta_info import ReferralMetaInfo

# TODO update the JSON string below
json = "{}"
# create an instance of ReferralMetaInfo from a JSON string
referral_meta_info_instance = ReferralMetaInfo.from_json(json)
# print the JSON string representation of the object
print(ReferralMetaInfo.to_json())

# convert the object into a dict
referral_meta_info_dict = referral_meta_info_instance.to_dict()
# create an instance of ReferralMetaInfo from a dict
referral_meta_info_from_dict = ReferralMetaInfo.from_dict(referral_meta_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


