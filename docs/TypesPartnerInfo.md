# TypesPartnerInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approved_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | The date when the Opportunity was approved. Deprecated: Use ApprovedTime instead. | [optional] 
**approved_time** | **str** | Date time when the Opportunity was approved | [optional] 
**contract_expiry_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | The contract expiration date for the partner. | [optional] 
**distributor** | **str** | The distributor in the case of 2-tier deals. | [optional] 
**extensions_count** | **int** | The number of rebate extensions. | [optional] 
**gcp_project_numbers** | **List[str]** | GCP Project numbers associated with the partner. | [optional] 
**incentive_eligibility** | **bool** | Indicates whether the partner is eligible for incentives for this Opportunity. | [optional] 
**incentive_type** | **str** | The type of incentive if the Opportunity is eligible for an incentive. | [optional] 
**rebate_expiration_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | The rebate expiration date for the partner. | [optional] 
**sub_billing_account_id** | **str** | The GCP billing subaccount ID. | [optional] 
**submit_time** | **str** | Date time when the Opportunity was submitted | [optional] 
**submitted_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | The date when the Opportunity was last submitted. Deprecated: Use SubmitTime instead. | [optional] 

## Example

```python
from suger_sdk_python.models.types_partner_info import TypesPartnerInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesPartnerInfo from a JSON string
types_partner_info_instance = TypesPartnerInfo.from_json(json)
# print the JSON string representation of the object
print(TypesPartnerInfo.to_json())

# convert the object into a dict
types_partner_info_dict = types_partner_info_instance.to_dict()
# create an instance of TypesPartnerInfo from a dict
types_partner_info_from_dict = TypesPartnerInfo.from_dict(types_partner_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


