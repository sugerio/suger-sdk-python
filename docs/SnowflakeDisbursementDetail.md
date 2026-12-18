# SnowflakeDisbursementDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**charge_type** | **str** |  | [optional] 
**consumer_account_locator** | **str** |  | [optional] 
**consumer_account_name** | **str** |  | [optional] 
**consumer_organization_name** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**event_date** | **datetime** |  | [optional] 
**event_type** | **str** |  | [optional] 
**fees** | **float** |  | [optional] 
**gross** | **float** |  | [optional] 
**invoice_date** | **str** |  | [optional] 
**listing_display_name** | **str** |  | [optional] 
**listing_global_name** | **str** |  | [optional] 
**listing_name** | **str** |  | [optional] 
**net_amount** | **float** |  | [optional] 
**stripe_display_number** | **str** |  | [optional] 
**taxes** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_disbursement_detail import SnowflakeDisbursementDetail

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeDisbursementDetail from a JSON string
snowflake_disbursement_detail_instance = SnowflakeDisbursementDetail.from_json(json)
# print the JSON string representation of the object
print(SnowflakeDisbursementDetail.to_json())

# convert the object into a dict
snowflake_disbursement_detail_dict = snowflake_disbursement_detail_instance.to_dict()
# create an instance of SnowflakeDisbursementDetail from a dict
snowflake_disbursement_detail_from_dict = SnowflakeDisbursementDetail.from_dict(snowflake_disbursement_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


