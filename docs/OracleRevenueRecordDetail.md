# OracleRevenueRecordDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount_after_tax_lc** | **float** |  | [optional] 
**buyer_id** | **str** |  | [optional] 
**channel_record_id** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**currency_code** | **str** |  | [optional] 
**customer_domain** | **str** |  | [optional] 
**customer_id** | **str** |  | [optional] 
**customer_name** | **str** |  | [optional] 
**disbursement_amount_usd** | **float** |  | [optional] 
**enterprise_period** | **str** |  | [optional] 
**enterprise_quarter** | **str** |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**fx_rate_lc_to_usd** | **float** |  | [optional] 
**listing_id** | **str** |  | [optional] 
**listing_name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**partner_id** | **str** |  | [optional] 
**partner_payment_lc** | **float** |  | [optional] 
**private_offer_id** | **str** |  | [optional] 
**private_offer_name** | **str** |  | [optional] 
**product_id** | **str** |  | [optional] 
**sku** | **str** |  | [optional] 
**tax_amount_lc** | **float** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**used_amount_lc** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_revenue_record_detail import OracleRevenueRecordDetail

# TODO update the JSON string below
json = "{}"
# create an instance of OracleRevenueRecordDetail from a JSON string
oracle_revenue_record_detail_instance = OracleRevenueRecordDetail.from_json(json)
# print the JSON string representation of the object
print(OracleRevenueRecordDetail.to_json())

# convert the object into a dict
oracle_revenue_record_detail_dict = oracle_revenue_record_detail_instance.to_dict()
# create an instance of OracleRevenueRecordDetail from a dict
oracle_revenue_record_detail_from_dict = OracleRevenueRecordDetail.from_dict(oracle_revenue_record_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


