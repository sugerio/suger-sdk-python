# OracleNamedLink


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name is the link label. | [optional] 
**url** | **str** | URL is the link target. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_named_link import OracleNamedLink

# TODO update the JSON string below
json = "{}"
# create an instance of OracleNamedLink from a JSON string
oracle_named_link_instance = OracleNamedLink.from_json(json)
# print the JSON string representation of the object
print(OracleNamedLink.to_json())

# convert the object into a dict
oracle_named_link_dict = oracle_named_link_instance.to_dict()
# create an instance of OracleNamedLink from a dict
oracle_named_link_from_dict = OracleNamedLink.from_dict(oracle_named_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


