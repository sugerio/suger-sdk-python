# ReadinessNotifiedEntry

Per-integration onboarding notification markers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data_feed_configured_at** | **datetime** | When the marketplace data feed enrollment was first observed as passed; starts the FIRST_SYNC_STALLED escalation clock. | [optional] 
**failure_claimed_at** | **datetime** | Failure-notification lease for this integration. | [optional] 
**failure_sent_at** | **datetime** |  | [optional] 
**first_verified_at** | **datetime** | When the integration was first observed with status VERIFIED; starts the 24h failure-grace clock. Never used for readiness participation. | [optional] 

## Example

```python
from suger_sdk_python.models.readiness_notified_entry import ReadinessNotifiedEntry

# TODO update the JSON string below
json = "{}"
# create an instance of ReadinessNotifiedEntry from a JSON string
readiness_notified_entry_instance = ReadinessNotifiedEntry.from_json(json)
# print the JSON string representation of the object
print(ReadinessNotifiedEntry.to_json())

# convert the object into a dict
readiness_notified_entry_dict = readiness_notified_entry_instance.to_dict()
# create an instance of ReadinessNotifiedEntry from a dict
readiness_notified_entry_from_dict = ReadinessNotifiedEntry.from_dict(readiness_notified_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


