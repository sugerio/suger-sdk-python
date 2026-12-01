# SugerDealRegistrationSourceObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | RFC 5322 Message-ID | [optional] 

## Example

```python
from suger_sdk_python.models.suger_deal_registration_source_object import SugerDealRegistrationSourceObject

# TODO update the JSON string below
json = "{}"
# create an instance of SugerDealRegistrationSourceObject from a JSON string
suger_deal_registration_source_object_instance = SugerDealRegistrationSourceObject.from_json(json)
# print the JSON string representation of the object
print(SugerDealRegistrationSourceObject.to_json())

# convert the object into a dict
suger_deal_registration_source_object_dict = suger_deal_registration_source_object_instance.to_dict()
# create an instance of SugerDealRegistrationSourceObject from a dict
suger_deal_registration_source_object_from_dict = SugerDealRegistrationSourceObject.from_dict(suger_deal_registration_source_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


