# CosellTCVByCurrency


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_amount** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 
**total_amount** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_tcvby_currency import CosellTCVByCurrency

# TODO update the JSON string below
json = "{}"
# create an instance of CosellTCVByCurrency from a JSON string
cosell_tcvby_currency_instance = CosellTCVByCurrency.from_json(json)
# print the JSON string representation of the object
print(CosellTCVByCurrency.to_json())

# convert the object into a dict
cosell_tcvby_currency_dict = cosell_tcvby_currency_instance.to_dict()
# create an instance of CosellTCVByCurrency from a dict
cosell_tcvby_currency_from_dict = CosellTCVByCurrency.from_dict(cosell_tcvby_currency_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


