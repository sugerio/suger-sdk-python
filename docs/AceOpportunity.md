# AceOpportunity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_opp_from_marketing_activity** | **str** | Note that the JSON field&#39;s first letter must be uppercase. | [optional] 
**a_ws_account_owner_email** | **str** |  | [optional] 
**a_ws_account_owner_name** | **str** |  | [optional] 
**a_ws_close_date** | **str** |  | [optional] 
**a_ws_closed_lost_reason** | **str** |  | [optional] 
**a_wsisv_success_manager_email** | **str** |  | [optional] 
**a_wsisv_success_manager_name** | **str** |  | [optional] 
**a_ws_partner_success_manager_email** | **str** |  | [optional] 
**a_ws_partner_success_manager_name** | **str** |  | [optional] 
**a_ws_sales_rep_email** | **str** |  | [optional] 
**a_ws_sales_rep_name** | **str** |  | [optional] 
**a_ws_stage** | **str** |  | [optional] 
**accept_by** | **datetime** |  | [optional] 
**additional_comments** | **str** |  | [optional] 
**apn_crm_lead_unique_identifier** | **str** |  | [optional] 
**apn_crm_unique_identifier** | **str** |  | [optional] 
**apn_reviewer_comments** | **str** |  | [optional] 
**aws_account_id** | **str** |  | [optional] 
**aws_products** | **List[str]** |  | [optional] 
**aws_sf_campaign_name** | **str** |  | [optional] 
**backwards_compatibility_changes** | **str** |  | [optional] 
**campaign_name** | **str** |  | [optional] 
**city** | **str** |  | [optional] 
**closed_lost_reason** | **str** |  | [optional] 
**competitive_tracking** | **str** |  | [optional] 
**competitive_tracking_other** | **str** |  | [optional] 
**contract_end_date** | **str** |  | [optional] 
**contract_start_date** | **str** |  | [optional] 
**cosell_convert_reason** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**created_by** | **str** |  | [optional] 
**created_date** | **datetime** |  | [optional] 
**customer_company_name** | **str** |  | [optional] 
**customer_duns** | **str** |  | [optional] 
**customer_email** | **str** |  | [optional] 
**customer_first_name** | **str** |  | [optional] 
**customer_last_name** | **str** |  | [optional] 
**customer_phone** | **str** |  | [optional] 
**customer_software_value** | **float** |  | [optional] 
**customer_software_value_currency** | **str** |  | [optional] 
**customer_title** | **str** |  | [optional] 
**customer_website** | **str** |  | [optional] 
**delivery_model** | **str** |  | [optional] 
**does_opp_belong_to_nat_sec** | **str** |  | [optional] 
**engagement_invitation_arn** | **str** | For Partner Central API inbound opportunity | [optional] 
**engagement_score** | **str** |  | [optional] 
**expected_monthly_aws_revenue** | **int** |  | [optional] 
**industry** | **str** |  | [optional] 
**industry_other** | **str** |  | [optional] 
**is_marketing_development_funded** | **str** |  | [optional] 
**last_modified_by** | **str** |  | [optional] 
**last_modified_date** | **datetime** |  | [optional] 
**marketing_activity_channel** | **str** |  | [optional] 
**marketing_activity_usecase** | **str** |  | [optional] 
**next_step** | **str** |  | [optional] 
**next_step_history** | **str** |  | [optional] 
**offers** | **List[str]** |  | [optional] 
**opportunity_owner_email** | **str** |  | [optional] 
**opportunity_owner_name** | **str** |  | [optional] 
**opportunity_ownership** | **str** |  | [optional] 
**opportunity_type** | **str** |  | [optional] 
**other_solution_offered** | **str** |  | [optional] 
**parent_opp_id** | **str** | When Opportunity Type is set to \&quot;Flat Renewal\&quot;.  Mandatory when partner needs to send updates to existing opportunities. | [optional] 
**partner_acceptance_date** | **datetime** |  | [optional] 
**partner_acceptance_status** | **str** |  | [optional] 
**partner_crm_unique_identifier** | **str** |  | [optional] 
**partner_developer_manager** | **str** |  | [optional] 
**partner_developer_manager_email** | **str** |  | [optional] 
**partner_primary_need_from_aws** | **str** |  | [optional] 
**partner_project_title** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**primary_contact_email** | **str** |  | [optional] 
**primary_contact_first_name** | **str** |  | [optional] 
**primary_contact_last_name** | **str** |  | [optional] 
**primary_contact_phone** | **str** |  | [optional] 
**primary_contact_title** | **str** |  | [optional] 
**procurement_type** | **str** |  | [optional] 
**project_description** | **str** |  | [optional] 
**recommended_next_best_actions** | **str** |  | [optional] 
**rejection_reason** | **str** |  | [optional] 
**sales_activities** | **str** |  | [optional] 
**solution_offered** | **List[str]** |  | [optional] 
**stage** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**street_address** | **str** |  | [optional] 
**suger_request_id** | **str** | Suger-internal field to store the request id. | [optional] 
**target_close_date** | **str** |  | [optional] 
**use_case** | **str** |  | [optional] 
**w_wpspdm** | **str** |  | [optional] 
**w_wpspdm_email** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.ace_opportunity import AceOpportunity

# TODO update the JSON string below
json = "{}"
# create an instance of AceOpportunity from a JSON string
ace_opportunity_instance = AceOpportunity.from_json(json)
# print the JSON string representation of the object
print(AceOpportunity.to_json())

# convert the object into a dict
ace_opportunity_dict = ace_opportunity_instance.to_dict()
# create an instance of AceOpportunity from a dict
ace_opportunity_from_dict = AceOpportunity.from_dict(ace_opportunity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


