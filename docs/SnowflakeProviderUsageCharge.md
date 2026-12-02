# SnowflakeProviderUsageCharge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description is an optional consumer-facing description. | [optional] 
**name** | **str** | Name is the event identifier passed to SYSTEM$CREATE_MARKETPLACE_CHARGE. | [optional] 
**price_per_unit** | **float** | PricePerUnit is the price charged per reported unit, in the listing currency. | [optional] 
**unit** | **str** | Unit is an optional free-form label shown to consumers (e.g. calls, GB). | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_provider_usage_charge import SnowflakeProviderUsageCharge

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeProviderUsageCharge from a JSON string
snowflake_provider_usage_charge_instance = SnowflakeProviderUsageCharge.from_json(json)
# print the JSON string representation of the object
print(SnowflakeProviderUsageCharge.to_json())

# convert the object into a dict
snowflake_provider_usage_charge_dict = snowflake_provider_usage_charge_instance.to_dict()
# create an instance of SnowflakeProviderUsageCharge from a dict
snowflake_provider_usage_charge_from_dict = SnowflakeProviderUsageCharge.from_dict(snowflake_provider_usage_charge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


