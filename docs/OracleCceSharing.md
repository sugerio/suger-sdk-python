# OracleCceSharing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**direction** | **str** |  | [optional] 
**initiating_party** | **str** |  | [optional] 
**recipient_party** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_sharing import OracleCceSharing

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceSharing from a JSON string
oracle_cce_sharing_instance = OracleCceSharing.from_json(json)
# print the JSON string representation of the object
print(OracleCceSharing.to_json())

# convert the object into a dict
oracle_cce_sharing_dict = oracle_cce_sharing_instance.to_dict()
# create an instance of OracleCceSharing from a dict
oracle_cce_sharing_from_dict = OracleCceSharing.from_dict(oracle_cce_sharing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


