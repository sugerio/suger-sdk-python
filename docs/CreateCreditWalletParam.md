# CreateCreditWalletParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**expire_time** | **datetime** | nullable | [optional] 
**name** | **str** |  | [optional] 
**start_time** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.create_credit_wallet_param import CreateCreditWalletParam

# TODO update the JSON string below
json = "{}"
# create an instance of CreateCreditWalletParam from a JSON string
create_credit_wallet_param_instance = CreateCreditWalletParam.from_json(json)
# print the JSON string representation of the object
print(CreateCreditWalletParam.to_json())

# convert the object into a dict
create_credit_wallet_param_dict = create_credit_wallet_param_instance.to_dict()
# create an instance of CreateCreditWalletParam from a dict
create_credit_wallet_param_from_dict = CreateCreditWalletParam.from_dict(create_credit_wallet_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


