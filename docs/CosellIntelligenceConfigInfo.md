# CosellIntelligenceConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_signals_enabled** | **bool** | Per-cloud signal toggles are optional. We use *bool so we can distinguish three states: - nil: not set — fall back to the legacy/global CosellIntelligenceSignalsEnabled value - true: explicitly enabled for this cloud - false: explicitly disabled for this cloud  This preserves backward compatibility for orgs that only have the legacy field set while allowing clients to make explicit per-cloud overrides. AwsSignalsEnabled controls whether AWS co-sell intelligence signals are enabled | [optional] 
**azure_signals_enabled** | **bool** | AzureSignalsEnabled controls whether Azure co-sell intelligence signals are enabled | [optional] 
**cosell_intelligence_signals_enabled** | **bool** | CosellIntelligenceSignalsEnabled controls whether co-sell intelligence signals are enabled for the organization | [optional] 
**gcp_signals_enabled** | **bool** | GcpSignalsEnabled controls whether GCP co-sell intelligence signals are enabled | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_intelligence_config_info import CosellIntelligenceConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of CosellIntelligenceConfigInfo from a JSON string
cosell_intelligence_config_info_instance = CosellIntelligenceConfigInfo.from_json(json)
# print the JSON string representation of the object
print(CosellIntelligenceConfigInfo.to_json())

# convert the object into a dict
cosell_intelligence_config_info_dict = cosell_intelligence_config_info_instance.to_dict()
# create an instance of CosellIntelligenceConfigInfo from a dict
cosell_intelligence_config_info_from_dict = CosellIntelligenceConfigInfo.from_dict(cosell_intelligence_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


