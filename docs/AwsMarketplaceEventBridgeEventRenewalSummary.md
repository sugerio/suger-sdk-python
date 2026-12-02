# AwsMarketplaceEventBridgeEventRenewalSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** |  | [optional] 
**lockout_date** | **datetime** |  | [optional] 
**lockout_reached** | **bool** |  | [optional] 
**renewal_date** | **datetime** |  | [optional] 
**tcv** | **str** |  | [optional] 
**termsfinalized_timestamp** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_marketplace_event_bridge_event_renewal_summary import AwsMarketplaceEventBridgeEventRenewalSummary

# TODO update the JSON string below
json = "{}"
# create an instance of AwsMarketplaceEventBridgeEventRenewalSummary from a JSON string
aws_marketplace_event_bridge_event_renewal_summary_instance = AwsMarketplaceEventBridgeEventRenewalSummary.from_json(json)
# print the JSON string representation of the object
print(AwsMarketplaceEventBridgeEventRenewalSummary.to_json())

# convert the object into a dict
aws_marketplace_event_bridge_event_renewal_summary_dict = aws_marketplace_event_bridge_event_renewal_summary_instance.to_dict()
# create an instance of AwsMarketplaceEventBridgeEventRenewalSummary from a dict
aws_marketplace_event_bridge_event_renewal_summary_from_dict = AwsMarketplaceEventBridgeEventRenewalSummary.from_dict(aws_marketplace_event_bridge_event_renewal_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


