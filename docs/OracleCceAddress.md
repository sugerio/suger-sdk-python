# OracleCceAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address_line1** | **str** |  | [optional] 
**address_line2** | **str** |  | [optional] 
**city** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**country_code** | **str** | CountryCode is the ISO 3166-1 alpha-2 code. Oracle requires it on a partner-created engagement. | [optional] 
**county** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**province** | **str** |  | [optional] 
**state** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_address import OracleCceAddress

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceAddress from a JSON string
oracle_cce_address_instance = OracleCceAddress.from_json(json)
# print the JSON string representation of the object
print(OracleCceAddress.to_json())

# convert the object into a dict
oracle_cce_address_dict = oracle_cce_address_instance.to_dict()
# create an instance of OracleCceAddress from a dict
oracle_cce_address_from_dict = OracleCceAddress.from_dict(oracle_cce_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


