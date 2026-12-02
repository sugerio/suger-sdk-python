# AIBillingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_email** | **str** | Override email for invoice delivery. If empty, invoices go to the org creator&#39;s email. | [optional] 
**disabled_at** | **datetime** | When AI usage was disabled, if applicable. | [optional] 
**disabled_reason** | [**AIBillingDisabledReason**](AIBillingDisabledReason.md) | Reason for AI usage being disabled, if applicable. Valid values: SPENDING_CAP_REACHED, MANUAL, PAYMENT_OVERDUE | [optional] 
**enabled** | **bool** | Whether AI usage billing is enabled for this organization. Default is true. Set to false to disable AI features. | [optional] 
**monthly_credit_cents** | **int** | Monthly credit in cents. Default is 10000 ($100). Set to 0 for no credit, or a custom value for VIP customers. | [optional] 
**monthly_spending_cap_cents** | **int** | Monthly spending cap in cents. Default is 50000 ($500). Set to nil for unlimited spending. | [optional] 

## Example

```python
from suger_sdk_python.models.ai_billing_config import AIBillingConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AIBillingConfig from a JSON string
ai_billing_config_instance = AIBillingConfig.from_json(json)
# print the JSON string representation of the object
print(AIBillingConfig.to_json())

# convert the object into a dict
ai_billing_config_dict = ai_billing_config_instance.to_dict()
# create an instance of AIBillingConfig from a dict
ai_billing_config_from_dict = AIBillingConfig.from_dict(ai_billing_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


