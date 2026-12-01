# StructsCosellFillerFieldMappingInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ao_mirroring_config** | [**StructsCosellAOMirroringConfig**](StructsCosellAOMirroringConfig.md) |  | [optional] 
**auto_accept_enabled** | **bool** | options for AutoAccept referrals from partner (inbound) Deprecated | [optional] 
**auto_create_inbound_contact** | **bool** |  | [optional] 
**auto_delete_enabled** | **bool** | options for AutoDelete rejected referrals (outbound) Deprecated | [optional] 
**auto_enrich_outbound_referral** | **bool** | AutoEnrichOutboundReferral is the option to auto-enrich the outbound referrals by the enrichment service. | [optional] 
**auto_share** | [**StructsCosellAutoShareConfig**](StructsCosellAutoShareConfig.md) |  | [optional] 
**auto_update_account** | [**StructsCosellAutoUpdateAccountConfig**](StructsCosellAutoUpdateAccountConfig.md) | options for AutoUpdate salesforce account upon some condition | [optional] 
**auto_update_contact** | [**StructsCosellAutoUpdateContactConfig**](StructsCosellAutoUpdateContactConfig.md) | options for AutoUpdate salesforce contact when AWS contacts are available | [optional] 
**auto_update_opportunity** | [**StructsCosellAutoUpdateOppConfig**](StructsCosellAutoUpdateOppConfig.md) | options for AutoUpdate salesforce opportunity upon some condition | [optional] 
**fillers** | **List[Dict[str, object]]** |  | [optional] 
**pre_acceptance_webhook** | **str** | PreAcceptanceWebhook is the webhook URL to call before accepting the inbound referral. Inbound referrals from Microsoft Partner Center may miss some fields, such as team member, deal value, etc. Without populating them first, the referral acceptance is impossible. And in the async mode where the referral acceptance is triggered by a SFDC flow, we need to rely on this highly customizable webhook to populate the missing fields first. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_filler_field_mapping_info import StructsCosellFillerFieldMappingInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellFillerFieldMappingInfo from a JSON string
structs_cosell_filler_field_mapping_info_instance = StructsCosellFillerFieldMappingInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellFillerFieldMappingInfo.to_json())

# convert the object into a dict
structs_cosell_filler_field_mapping_info_dict = structs_cosell_filler_field_mapping_info_instance.to_dict()
# create an instance of StructsCosellFillerFieldMappingInfo from a dict
structs_cosell_filler_field_mapping_info_from_dict = StructsCosellFillerFieldMappingInfo.from_dict(structs_cosell_filler_field_mapping_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


