# PaymentTransactionListPaymentTransactionsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **int** |  | [optional] 
**offset** | **int** |  | [optional] 
**total** | **int** |  | [optional] 
**transactions** | [**List[BillingPaymentTransaction]**](BillingPaymentTransaction.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.payment_transaction_list_payment_transactions_response import PaymentTransactionListPaymentTransactionsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentTransactionListPaymentTransactionsResponse from a JSON string
payment_transaction_list_payment_transactions_response_instance = PaymentTransactionListPaymentTransactionsResponse.from_json(json)
# print the JSON string representation of the object
print(PaymentTransactionListPaymentTransactionsResponse.to_json())

# convert the object into a dict
payment_transaction_list_payment_transactions_response_dict = payment_transaction_list_payment_transactions_response_instance.to_dict()
# create an instance of PaymentTransactionListPaymentTransactionsResponse from a dict
payment_transaction_list_payment_transactions_response_from_dict = PaymentTransactionListPaymentTransactionsResponse.from_dict(payment_transaction_list_payment_transactions_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


