# OrganizationInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ai_billing_config** | [**AIBillingConfig**](AIBillingConfig.md) | Store the AI billing configuration information of the organization. Used for Stripe-based AI usage billing. | [optional] 
**client_signup_page_config_info** | [**ClientSignupPageConfigInfo**](ClientSignupPageConfigInfo.md) | Store the new client signup page configuration information of the organization. | [optional] 
**cosell_account_mapping_configs** | [**List[CosellAccountMappingConfig]**](CosellAccountMappingConfig.md) | CosellAccountMappingConfigs store the per-CRM Account / Opportunity field-name overrides consumed by partner-contact-metrics and other PRM read paths. One entry per (organization, CrmPartner). Nil or absent entry for a partner ⇒ no override saved ⇒ all slots default to standard field names. See pkg/structs/cosell_mapping.go. | [optional] 
**cosell_agent_blocked_terms** | **List[str]** | CosellAgentBlockedTerms are terms this org&#39;s AI agents may never send to a cloud partner, on top of Suger&#39;s never-share list. Set by Suger staff, not part of the customer-editable agent settings. | [optional] 
**cosell_agent_config_info** | [**StructsCosellAgentConfigInfo**](StructsCosellAgentConfigInfo.md) | CosellAgentConfigInfo is the Co-sell Agent settings (see CosellAgentConfigInfo). | [optional] 
**cosell_config_info_v2** | [**List[StructsCosellConfigInfo]**](StructsCosellConfigInfo.md) | Store the cosell configuration information of the organization. | [optional] 
**cosell_filler_config_info** | [**List[StructsCosellFillerConfigInfo]**](StructsCosellFillerConfigInfo.md) | Store the cosell configuration fillers | [optional] 
**cosell_intelligence_config_info** | [**CosellIntelligenceConfigInfo**](CosellIntelligenceConfigInfo.md) | Store the cosell intelligence configuration information of the organization. | [optional] 
**cosell_lead_enrichment_configs** | [**List[CosellLeadEnrichmentConfig]**](CosellLeadEnrichmentConfig.md) | CosellLeadEnrichmentConfigs store the AWS lead-enrichment mappings (PE-11196): which CRM field or fixed value feeds each AWS lead input, the CRM-to-AWS industry translation, and the automation rule. One entry per (CrmPartner, SourceObject) — at most two, since a Salesforce Lead and a Salesforce Contact need separate mappings. Absent ⇒ the organization has not configured lead enrichment and the scheduled run skips it. See pkg/structs/cosell_lead_enrichment.go. | [optional] 
**funding_application_field_mapping_config_info** | [**List[StructsFundingApplicationFieldMappingConfigInfo]**](StructsFundingApplicationFieldMappingConfigInfo.md) | Store funding application field mapping config info list. | [optional] 
**hidden_navigation_items** | [**List[StructsNavigationItemID]**](StructsNavigationItemID.md) | HiddenNavigationItems lists the left-navigation entries the org&#39;s admin has hidden from the Service Quota panel. An entry renders only when its service is enabled AND it is not in this set; absent/empty means every entry of an enabled service is shown. Customer-writable (org admin) via PATCH /org/:orgId/navigationVisibility. See pkg/structs/navigation.go. | [optional] 
**notification_config_info** | [**NotificationConfigInfo**](NotificationConfigInfo.md) | Store the notification configuration information of the organization. | [optional] 
**offer_filler_config_infos** | [**List[OfferFillerConfigInfo]**](OfferFillerConfigInfo.md) | Store the offer preview by field-mapping-v2 filler configs Deprecated | [optional] 
**offer_filler_crm_partner_config_infos** | [**Dict[str, OfferFillerCrmPartnerConfigInfo]**](OfferFillerCrmPartnerConfigInfo.md) | Deprecated | [optional] 
**onboarding_info** | [**OnboardingInfo**](OnboardingInfo.md) | Store the Get Started onboarding intent + notification markers. Completion state is never stored — it is derived (see OnboardingStatus). | [optional] 
**organization_config_info** | [**OrganizationConfigInfo**](OrganizationConfigInfo.md) | Store the basic configuration information of the organization. | [optional] 
**private_offer_config_info** | [**PrivateOfferConfigInfo**](PrivateOfferConfigInfo.md) | Store the private offer configuration information of the organization. TODO: migrate the OfferFillerConfigInfos &amp; OfferFillerCrmPartnerConfigInfos to PrivateOfferConfigInfo. | [optional] 
**sso_config_info** | [**SSOConfigInfo**](SSOConfigInfo.md) | Store the SSO configuration information of the organization. | [optional] 
**subdomains** | **List[str]** | Subdomains are a PARTNER org&#39;s other email domains (e.g. thinkahead.com for ahead.com), PE-12922. Each is treated as the org&#39;s own email domain when people are matched to it, and belongs to one org across Suger. Only Suger support adds one, by approving an ADD_ORGANIZATION_SUBDOMAIN manage request (prmshared.AddOrgSubdomain); org admins cannot set them. | [optional] 
**usage_metering_config_info** | [**UsageMeteringConfigInfo**](UsageMeteringConfigInfo.md) | Store the usage metering configuration information of the organization. | [optional] 

## Example

```python
from suger_sdk_python.models.organization_info import OrganizationInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OrganizationInfo from a JSON string
organization_info_instance = OrganizationInfo.from_json(json)
# print the JSON string representation of the object
print(OrganizationInfo.to_json())

# convert the object into a dict
organization_info_dict = organization_info_instance.to_dict()
# create an instance of OrganizationInfo from a dict
organization_info_from_dict = OrganizationInfo.from_dict(organization_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


