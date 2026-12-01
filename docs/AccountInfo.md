# AccountInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_date** | **str** | CreatedDate is the account creation date in Salesforce (YYYY-MM-DD format). | [optional] 
**domain** | **str** | Domain is the account&#39;s domain extracted from the Website field in Salesforce. | [optional] 
**id** | **str** | ID is the Salesforce account ID. | [optional] 
**industry** | **str** | Industry is the account&#39;s industry classification from Salesforce. | [optional] 
**last_referral_time** | **str** | LastReferralTime is the timestamp of the most recent referral this contact participated in for this account. Value is COALESCE(referral.external_creation_time, referral.creation_time) — \&quot;when the referral was shared with the partner platform\&quot;. Populated daily by the partner_contact_metrics Temporal workflow and drives the SFDC Account Mapping freshness badge (PE-9161). For Predicted accounts this value is inherited from the source org&#39;s contact (via domain matching + CRM privacy filter). | [optional] 
**name** | **str** | Name is the account name (fetched from Salesforce). | [optional] 
**opportunities** | [**List[OpportunityInfo]**](OpportunityInfo.md) | Opportunities contains the Salesforce opportunities for this account. Fetched via SOQL relationship query during cron workflow. | [optional] 
**partner_contact_collaboration_score** | [**PartnerContactCollaborationScore**](PartnerContactCollaborationScore.md) | PartnerContactCollaborationScore is the nightly Layer 2 collaboration score for this (org, contact, account). Written exclusively by the Layer 2 step inside WorkflowComputePartnerContactMetrics; preserved across nightly Accounts[] rebuilds by MergeAccountsAndUpdateSources. | [optional] 
**source** | **str** | Source indicates how this account was added to the partner contact. \&quot;Predicted\&quot;: Added through domain matching in predicted contacts workflow. \&quot;Referral\&quot;: Added through actual referral activity, or transitioned from Predicted. \&quot;Upload\&quot;: Added by an admin CSV upload. Precedence (never downgrade): Predicted &lt; Upload &lt; Referral. Lifecycle: Predicted → Upload (CSV upload) / → Referral (referral activity). Uses PartnerContactSource* constants. | [optional] 
**type** | **str** | Type is the account type from Salesforce (e.g., \&quot;Customer\&quot;, \&quot;Prospect\&quot;, \&quot;Target\&quot;). | [optional] 
**uploaded_at** | **str** | UploadedAt is when this upload mapping was created or last re-uploaded. Set only when Source &#x3D;&#x3D; PartnerContactSourceUpload. | [optional] 
**uploaded_by** | **str** | UploadedBy is the user ID that created or last refreshed this account mapping via CSV upload. Set only when Source &#x3D;&#x3D; PartnerContactSourceUpload. | [optional] 

## Example

```python
from suger_sdk_python.models.account_info import AccountInfo

# TODO update the JSON string below
json = "{}"
# create an instance of AccountInfo from a JSON string
account_info_instance = AccountInfo.from_json(json)
# print the JSON string representation of the object
print(AccountInfo.to_json())

# convert the object into a dict
account_info_dict = account_info_instance.to_dict()
# create an instance of AccountInfo from a dict
account_info_from_dict = AccountInfo.from_dict(account_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


