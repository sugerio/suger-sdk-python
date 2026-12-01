# GCPOpportunity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approved_date** | **datetime** |  | [optional] 
**authority** | **str** |  | [optional] 
**budget** | **str** |  | [optional] 
**campaign_code** | **str** |  | [optional] 
**close_date** | **datetime** |  | [optional] 
**close_date_push_count** | **int** |  | [optional] 
**confidential** | **bool** |  | [optional] 
**contract_expiry_date** | **datetime** |  | [optional] 
**contract_length_months** | **int** |  | [optional] 
**contract_vehicle** | **str** |  | [optional] 
**customer_address_administrative_area** | **str** |  | [optional] 
**customer_address_language_code** | **str** |  | [optional] 
**customer_address_lines** | **List[str]** |  | [optional] 
**customer_address_locality** | **str** |  | [optional] 
**customer_address_organization** | **str** |  | [optional] 
**customer_address_postal_code** | **str** |  | [optional] 
**customer_address_recipients** | **List[str]** |  | [optional] 
**customer_address_region_code** | **str** |  | [optional] 
**customer_address_revision** | **int** |  | [optional] 
**customer_address_sorting_code** | **str** |  | [optional] 
**customer_address_sublocality** | **str** |  | [optional] 
**customer_contact_email** | **str** |  | [optional] 
**customer_contact_family_name** | **str** |  | [optional] 
**customer_contact_given_name** | **str** |  | [optional] 
**customer_contact_phone** | **Dict[str, object]** |  | [optional] 
**customer_contact_requested** | **bool** |  | [optional] 
**customer_contacts** | **List[object]** |  | [optional] 
**customer_display_name** | **str** |  | [optional] 
**customer_domain** | **str** |  | [optional] 
**customer_employee_count** | **int** |  | [optional] 
**customer_industry** | **str** |  | [optional] 
**customer_organization_name** | **str** |  | [optional] 
**customer_region** | **str** |  | [optional] 
**deal_number** | **str** |  | [optional] 
**deal_size** | **Dict[str, str]** |  | [optional] 
**decision_phase** | **str** |  | [optional] 
**delivery_model** | **str** |  | [optional] 
**distributor** | **str** |  | [optional] 
**estimated_close_date** | **datetime** |  | [optional] 
**extensions_count** | **int** |  | [optional] 
**gcp_created_date** | **datetime** |  | [optional] 
**gcp_creator_email** | **str** |  | [optional] 
**gcp_name** | **str** |  | [optional] 
**gcp_owner** | **str** |  | [optional] 
**gcp_owner_email** | **str** |  | [optional] 
**gcp_project_numbers** | **List[str]** |  | [optional] 
**gcp_source** | **str** |  | [optional] 
**gcp_stage** | **str** |  | [optional] 
**gcp_state** | **str** |  | [optional] 
**gcp_state_description** | **str** |  | [optional] 
**gcp_updated_date** | **datetime** |  | [optional] 
**gcp_watermark** | **float** |  | [optional] 
**id** | **str** |  | [optional] 
**incentive_eligibility** | **bool** |  | [optional] 
**incentive_type** | **str** |  | [optional] 
**indirect_partner_entity** | **str** |  | [optional] 
**isv_solution_connect_deal** | **bool** |  | [optional] 
**legal_language_accepted** | **bool** |  | [optional] 
**lost_main_reason** | **str** |  | [optional] 
**lost_reason** | **str** |  | [optional] 
**lost_rejected_reason_details** | **str** |  | [optional] 
**mssp_deal** | **bool** |  | [optional] 
**need** | **str** |  | [optional] 
**operation_type** | **str** |  | [optional] 
**opportunity_amount** | **Dict[str, str]** |  | [optional] 
**opportunity_description** | **str** |  | [optional] 
**opportunity_display_name** | **str** |  | [optional] 
**opportunity_lines** | **List[object]** |  | [optional] 
**opportunity_team_members** | **List[object]** |  | [optional] 
**opportunity_type** | **str** |  | [optional] 
**partner_entity** | **str** |  | [optional] 
**partner_ready_to_close** | **str** |  | [optional] 
**prm_site_details** | **str** |  | [optional] 
**product_category** | **List[str]** |  | [optional] 
**product_family** | **List[str]** |  | [optional] 
**public_sector** | **bool** |  | [optional] 
**rebate_expiration_date** | **datetime** |  | [optional] 
**rebate_extensions** | **List[object]** |  | [optional] 
**subbilling_account_id** | **str** |  | [optional] 
**submitted_date** | **datetime** |  | [optional] 
**support_level** | **str** |  | [optional] 
**timeline** | **str** |  | [optional] 
**win_loss_additional_context** | **str** |  | [optional] 
**win_loss_products** | **List[str]** |  | [optional] 
**win_main_reason** | **str** |  | [optional] 
**won_reason** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_opportunity import GCPOpportunity

# TODO update the JSON string below
json = "{}"
# create an instance of GCPOpportunity from a JSON string
gcp_opportunity_instance = GCPOpportunity.from_json(json)
# print the JSON string representation of the object
print(GCPOpportunity.to_json())

# convert the object into a dict
gcp_opportunity_dict = gcp_opportunity_instance.to_dict()
# create an instance of GCPOpportunity from a dict
gcp_opportunity_from_dict = GCPOpportunity.from_dict(gcp_opportunity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


