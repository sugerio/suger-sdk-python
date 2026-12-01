# UpdateCreditWalletParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expire_time** | **datetime** |  | [optional] 
**start_time** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.update_credit_wallet_param import UpdateCreditWalletParam

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCreditWalletParam from a JSON string
update_credit_wallet_param_instance = UpdateCreditWalletParam.from_json(json)
# print the JSON string representation of the object
print(UpdateCreditWalletParam.to_json())

# convert the object into a dict
update_credit_wallet_param_dict = update_credit_wallet_param_instance.to_dict()
# create an instance of UpdateCreditWalletParam from a dict
update_credit_wallet_param_from_dict = UpdateCreditWalletParam.from_dict(update_credit_wallet_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


