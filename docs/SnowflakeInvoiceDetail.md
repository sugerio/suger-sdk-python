# SnowflakeInvoiceDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_id** | **str** |  | [optional] 
**consumer_account_locator** | **str** |  | [optional] 
**consumer_account_name** | **str** |  | [optional] 
**consumer_billing_email_address** | **str** |  | [optional] 
**consumer_company_name** | **str** |  | [optional] 
**consumer_organization_name** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**disbursements** | [**List[SnowflakeDisbursementDetail]**](SnowflakeDisbursementDetail.md) |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**expected_payout_amount** | **float** |  | [optional] 
**fees** | **float** |  | [optional] 
**invoice_date** | **str** |  | [optional] 
**invoice_status** | **str** |  | [optional] 
**listing_display_name** | **str** |  | [optional] 
**listing_global_name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**po_number** | **str** |  | [optional] 
**product_id** | **str** |  | [optional] 
**sales_tax_amount** | **float** |  | [optional] 
**stripe_display_number** | **str** |  | [optional] 
**total_billed_amount** | **float** |  | [optional] 
**usage_month** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_invoice_detail import SnowflakeInvoiceDetail

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeInvoiceDetail from a JSON string
snowflake_invoice_detail_instance = SnowflakeInvoiceDetail.from_json(json)
# print the JSON string representation of the object
print(SnowflakeInvoiceDetail.to_json())

# convert the object into a dict
snowflake_invoice_detail_dict = snowflake_invoice_detail_instance.to_dict()
# create an instance of SnowflakeInvoiceDetail from a dict
snowflake_invoice_detail_from_dict = SnowflakeInvoiceDetail.from_dict(snowflake_invoice_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


