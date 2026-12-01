# SugerCommissionPreview


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | Amount is the computed commission. 0 is a legitimate resolved value (Percentage&#x3D;0, Fixed&#x3D;0, or deal-below-MinDealValue); see ComputeCommissionValue for the resolution rules. | [optional] 
**currency** | **str** | Currency is the ISO 4217 code paired with Amount. For Fixed Amount model this is ShareCurrency; for Percentage / TBD it rides the deal currency. | [optional] 
**guardrail_reason** | [**StructsSugerCommissionGuardrailReason**](StructsSugerCommissionGuardrailReason.md) | GuardrailReason explains why the displayed amount may differ from a naive rate × deal-value computation, so the frontend can surface a caption without recomputing or needing the deal value. Empty when no guardrail applies. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_commission_preview import SugerCommissionPreview

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCommissionPreview from a JSON string
suger_commission_preview_instance = SugerCommissionPreview.from_json(json)
# print the JSON string representation of the object
print(SugerCommissionPreview.to_json())

# convert the object into a dict
suger_commission_preview_dict = suger_commission_preview_instance.to_dict()
# create an instance of SugerCommissionPreview from a dict
suger_commission_preview_from_dict = SugerCommissionPreview.from_dict(suger_commission_preview_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


