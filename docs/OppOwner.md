# OppOwner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | Email is the opportunity owner&#39;s email address. | [optional] 
**name** | **str** | Name is the opportunity owner&#39;s name. | [optional] 

## Example

```python
from suger_sdk_python.models.opp_owner import OppOwner

# TODO update the JSON string below
json = "{}"
# create an instance of OppOwner from a JSON string
opp_owner_instance = OppOwner.from_json(json)
# print the JSON string representation of the object
print(OppOwner.to_json())

# convert the object into a dict
opp_owner_dict = opp_owner_instance.to_dict()
# create an instance of OppOwner from a dict
opp_owner_from_dict = OppOwner.from_dict(opp_owner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


