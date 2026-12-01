# SugerDealRegistrationDraft


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ask_message_ids** | **List[str]** | AskMessageIDs is the subset of KnownMessageIDs that are OUR OWN outbound gap-filling asks (ActivityMaybeAskDealRegGaps), in send order. | [optional] 
**ask_rounds** | **int** | AskRounds counts how many gap-filling asks have been sent. ActivityMaybeAskDealRegGaps caps this at 2 so an unresponsive or endlessly-partial thread doesn&#39;t nag a partner forever. | [optional] 
**asked_contacts** | **List[str]** | AskedContacts is every recipient email a gap-filling ask has been sent to — a reply from any of them is accepted onto this draft&#39;s thread even when it doesn&#39;t equal SenderEmail. | [optional] 
**created_referral_id** | **str** | CreatedReferralID is set when the ISV confirmed this draft (ConfirmDealRegistrationDraft) — the referral the thread now belongs to. Only ever set on a soft-deleted (status DELETED) draft row: a later reply on the same thread correlates to the draft by Message-ID as before, but is routed onto this referral&#39;s Activity timeline (recordInboundEmailForReferral) instead of resurrecting a new draft. | [optional] 
**extracted_contacts** | [**List[SugerDealRegistrationContact]**](SugerDealRegistrationContact.md) | ExtractedContacts are the customer-side contacts the AI extraction (PE-11531 slice 3, cosell/suger.ActivityExtractDealRegistrationDraft) found in the source email. Surfaced on the ISV review screen for reference only — they are NOT auto-mapped onto the referral (neither SugerCustomerInfo nor SugerOpportunity has a customer-contacts field); an ISV who wants to act on one copies it in manually. | [optional] 
**extraction_error** | **str** |  | [optional] 
**extraction_status** | **str** | PENDING | COMPLETED | FAILED | [optional] 
**known_message_ids** | **List[str]** | KnownMessageIDs is every Message-ID belonging to this draft&#39;s email thread — the originating email, every correlated reply, and every outbound gap-filling ask — used to correlate a newly inbound email to this draft via its In-Reply-To/References headers (recordDealRegistrationDraft&#39;s thread-correlation step). | [optional] 
**last_ask_at** | **datetime** | LastAskAt is when the most recent gap-filling ask was sent. | [optional] 
**matched_partnership_id** | **str** |  | [optional] 
**originating_message_id** | **str** | RFC 5322 Message-ID | [optional] 
**ready_notified_at** | **datetime** | ReadyNotifiedAt stamps the one-and-only \&quot;ready to confirm\&quot; notification (ActivityNotifyDealRegReady). Non-nil means it has been sent — the notification must never repeat, or every later reply on the thread would re-send it. | [optional] 
**sender_auth_tier** | **str** | SenderAuthTier is stamped at draft creation — see SugerDealRegistrationDraftSenderAuthTier. | [optional] 
**sender_email** | **str** |  | [optional] 
**sender_name** | **str** |  | [optional] 
**slack** | [**SugerDealRegistrationSlackSource**](SugerDealRegistrationSlackSource.md) | Slack is set only on Source&#x3D;SLACK drafts (PE-11532): the thread the deal was discussed in. ConfirmDealRegistrationDraft posts its receipt there. | [optional] 
**source** | **str** | \&quot;EMAIL\&quot; | [optional] 
**source_objects** | [**List[SugerDealRegistrationSourceObject]**](SugerDealRegistrationSourceObject.md) | SourceObjects is every email — the originating message plus every correlated follow-up reply — that has contributed extraction input to this draft, oldest first. | [optional] 
**suggested_confirmation_contact** | [**PartnerChampionContact**](PartnerChampionContact.md) | SuggestedConfirmationContact is who at the partner should confirm a Slack draft&#39;s deal (PE-11532): the Slack member who raised it, when that person is not one of the ISV&#39;s own Suger members. Resolved server-side from their Slack profile; the console prefills the confirm dialog&#39;s confirmation contact with it, and the ISV can change it. | [optional] 
**thread_participants** | **List[str]** | ThreadParticipants is every To/Cc address on the draft&#39;s originating email, lowercased, excluding our own sesDomain addresses (the dealreg-&lt;orgId&gt;@ / cosell-&lt;referralId&gt;@ sinks themselves) — threadParticipantsFromEnvelope in inbound_email.go. This is the ISV member&#39;s per-deal trust grant: a reply from any of these addresses is accepted onto the thread as a follow-up (dealRegistrationFollowUpAuthorized) even though it isn&#39;t SenderEmail. Since PE-11531 restricted draft creation to ORG_MEMBER only, this is how a partner participates in a thread they could never have originated themselves — the ISV CCs (or TOs) them on the original email. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_deal_registration_draft import SugerDealRegistrationDraft

# TODO update the JSON string below
json = "{}"
# create an instance of SugerDealRegistrationDraft from a JSON string
suger_deal_registration_draft_instance = SugerDealRegistrationDraft.from_json(json)
# print the JSON string representation of the object
print(SugerDealRegistrationDraft.to_json())

# convert the object into a dict
suger_deal_registration_draft_dict = suger_deal_registration_draft_instance.to_dict()
# create an instance of SugerDealRegistrationDraft from a dict
suger_deal_registration_draft_from_dict = SugerDealRegistrationDraft.from_dict(suger_deal_registration_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


