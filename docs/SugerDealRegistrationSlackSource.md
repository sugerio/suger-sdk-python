# SugerDealRegistrationSlackSource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**author_name** | **str** |  | [optional] 
**author_slack_user_id** | **str** |  | [optional] 
**channel_id** | **str** |  | [optional] 
**team_id** | **str** |  | [optional] 
**thread_ts** | **str** | ThreadTS is the root message ts of the thread; replies for this draft go here. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_deal_registration_slack_source import SugerDealRegistrationSlackSource

# TODO update the JSON string below
json = "{}"
# create an instance of SugerDealRegistrationSlackSource from a JSON string
suger_deal_registration_slack_source_instance = SugerDealRegistrationSlackSource.from_json(json)
# print the JSON string representation of the object
print(SugerDealRegistrationSlackSource.to_json())

# convert the object into a dict
suger_deal_registration_slack_source_dict = suger_deal_registration_slack_source_instance.to_dict()
# create an instance of SugerDealRegistrationSlackSource from a dict
suger_deal_registration_slack_source_from_dict = SugerDealRegistrationSlackSource.from_dict(suger_deal_registration_slack_source_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


