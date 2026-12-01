# CosellMonthlyTCV


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **str** |  | [optional] 
**tcv** | [**List[CosellTCVByMonth]**](CosellTCVByMonth.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_monthly_tcv import CosellMonthlyTCV

# TODO update the JSON string below
json = "{}"
# create an instance of CosellMonthlyTCV from a JSON string
cosell_monthly_tcv_instance = CosellMonthlyTCV.from_json(json)
# print the JSON string representation of the object
print(CosellMonthlyTCV.to_json())

# convert the object into a dict
cosell_monthly_tcv_dict = cosell_monthly_tcv_instance.to_dict()
# create an instance of CosellMonthlyTCV from a dict
cosell_monthly_tcv_from_dict = CosellMonthlyTCV.from_dict(cosell_monthly_tcv_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


