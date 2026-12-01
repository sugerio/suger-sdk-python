# LibBillingAwsBillingEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** |  | [optional] 
**action_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**agreement_id** | **str** |  | [optional] 
**amount** | **float** |  | [optional] 
**balance_impacting** | **int** |  | [optional] 
**bank_trace_id** | **str** |  | [optional] 
**billing_address_id** | **str** |  | [optional] 
**broker_id** | **str** |  | [optional] 
**buyer_id** | **str** |  | [optional] 
**buyer_transaction_reference_id** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**data_feed_product_id** | **str** |  | [optional] 
**disbursement_billing_event_id** | **str** |  | [optional] 
**disbursement_reference_number** | **str** |  | [optional] 
**end_user_account_id** | **str** |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**from_account_id** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**insert_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**invoice_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**invoice_id** | **str** |  | [optional] 
**offer_id** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**parent_billing_event_id** | **str** |  | [optional] 
**payment_due_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**product_id** | **str** |  | [optional] 
**refunded_buyer_transaction_reference_id** | **str** |  | [optional] 
**to_account_id** | **str** |  | [optional] 
**transaction_reference_id** | **str** |  | [optional] 
**transaction_type** | **str** |  | [optional] 
**usage_period_end_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 
**usage_period_start_date** | [**DatabaseSqlNullTime**](DatabaseSqlNullTime.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_billing_aws_billing_event import LibBillingAwsBillingEvent

# TODO update the JSON string below
json = "{}"
# create an instance of LibBillingAwsBillingEvent from a JSON string
lib_billing_aws_billing_event_instance = LibBillingAwsBillingEvent.from_json(json)
# print the JSON string representation of the object
print(LibBillingAwsBillingEvent.to_json())

# convert the object into a dict
lib_billing_aws_billing_event_dict = lib_billing_aws_billing_event_instance.to_dict()
# create an instance of LibBillingAwsBillingEvent from a dict
lib_billing_aws_billing_event_from_dict = LibBillingAwsBillingEvent.from_dict(lib_billing_aws_billing_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


