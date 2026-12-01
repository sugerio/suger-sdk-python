# LibBillingAzureCmaRevenue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**azure_asset_id** | **str** |  | [optional] 
**azure_billing_account_id** | **str** |  | [optional] 
**azure_customer_id** | **str** |  | [optional] 
**azure_offer_id** | **str** |  | [optional] 
**azure_plan_id** | **str** |  | [optional] 
**billing_model** | **str** |  | [optional] 
**buyer_id** | **str** |  | [optional] 
**earning_id** | **str** |  | [optional] 
**earning_usd** | **float** |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**estimated_payout_month** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**invoice_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**invoice_due_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**invoice_id** | **str** |  | [optional] 
**offer_id** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**payment_id** | **str** |  | [optional] 
**payment_sent_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**payment_status** | **str** |  | [optional] 
**payout_status** | **str** |  | [optional] 
**product_id** | **str** |  | [optional] 
**program_name** | **str** |  | [optional] 
**purchase_record_id** | **str** |  | [optional] 
**reseller_city** | **str** |  | [optional] 
**reseller_company** | **str** |  | [optional] 
**reseller_country** | **str** |  | [optional] 
**reseller_email** | **str** |  | [optional] 
**reseller_id** | **str** |  | [optional] 
**reseller_state** | **str** |  | [optional] 
**revenue_usd** | **float** |  | [optional] 
**term_end_date** | **str** |  | [optional] 
**term_start_date** | **str** |  | [optional] 
**transaction_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_billing_azure_cma_revenue import LibBillingAzureCmaRevenue

# TODO update the JSON string below
json = "{}"
# create an instance of LibBillingAzureCmaRevenue from a JSON string
lib_billing_azure_cma_revenue_instance = LibBillingAzureCmaRevenue.from_json(json)
# print the JSON string representation of the object
print(LibBillingAzureCmaRevenue.to_json())

# convert the object into a dict
lib_billing_azure_cma_revenue_dict = lib_billing_azure_cma_revenue_instance.to_dict()
# create an instance of LibBillingAzureCmaRevenue from a dict
lib_billing_azure_cma_revenue_from_dict = LibBillingAzureCmaRevenue.from_dict(lib_billing_azure_cma_revenue_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


