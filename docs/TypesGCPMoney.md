# TypesGCPMoney


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency_code** | **str** | The three-letter currency code defined in ISO 4217. | [optional] 
**nanos** | **int** | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive | [optional] 
**units** | **str** | The whole units of the amount. For example if currencyCode is \&quot;USD\&quot;, then 1 unit is one US dollar. | [optional] 

## Example

```python
from suger_sdk_python.models.types_gcp_money import TypesGCPMoney

# TODO update the JSON string below
json = "{}"
# create an instance of TypesGCPMoney from a JSON string
types_gcp_money_instance = TypesGCPMoney.from_json(json)
# print the JSON string representation of the object
print(TypesGCPMoney.to_json())

# convert the object into a dict
types_gcp_money_dict = types_gcp_money_instance.to_dict()
# create an instance of TypesGCPMoney from a dict
types_gcp_money_from_dict = TypesGCPMoney.from_dict(types_gcp_money_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


