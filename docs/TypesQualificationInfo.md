# TypesQualificationInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authority** | **str** | Required. Authority. Cannot be edited after the Opportunity is Approved. | [optional] 
**budget** | **str** | Required. Budget. Cannot be edited after the Opportunity is Approved. | [optional] 
**campaign_code** | **str** | Optional. Valid campaign name for the selected customer&#39;s region and products | [optional] 
**contract_length_months** | **int** | Required. Contract terms in months. | [optional] 
**deal_number** | **str** | Output only. System generated unique deal identifier. | [optional] 
**deal_size** | [**TypesGCPMoney**](TypesGCPMoney.md) | Required. Target budget/estimated cost. Cannot be edited after the Opportunity is Approved. | [optional] 
**decision_phase** | **str** | Required. Decision Phase. | [optional] 
**estimated_close_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | Required. Target deal close date in UTC. Cannot be edited after the Opportunity is Approved. | [optional] 
**legal_language_accepted** | **bool** | Required. Is the legal_language accepted? Needs to be true for the Opportunity to be created. | [optional] 
**mssp_deal** | **bool** | Optional. Flag to highlight if the partner will also act as MSSP (Managed Security Service Provided). | [optional] 
**need** | **str** | Required. Need. Cannot be edited after the Opportunity is Approved. | [optional] 
**operation_type** | **str** | Required. Transaction Operation type for which the Opportunity is being created. | [optional] 
**public_sector** | **bool** | Optional. Is the customer is a public sector organization and requires competing offers from multiple vendors. Can be edited after the Opportunity is approved. Default: false. | [optional] 
**quantity** | **int** | Optional. Number of seats or licenses. Default: 1. Can&#39;t be edited after the Opportunity is Accepted. | [optional] 
**timeline** | **str** | Required. Timeline. Cannot be edited after the Opportunity is Approved. | [optional] 

## Example

```python
from suger_sdk_python.models.types_qualification_info import TypesQualificationInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesQualificationInfo from a JSON string
types_qualification_info_instance = TypesQualificationInfo.from_json(json)
# print the JSON string representation of the object
print(TypesQualificationInfo.to_json())

# convert the object into a dict
types_qualification_info_dict = types_qualification_info_instance.to_dict()
# create an instance of TypesQualificationInfo from a dict
types_qualification_info_from_dict = TypesQualificationInfo.from_dict(types_qualification_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


