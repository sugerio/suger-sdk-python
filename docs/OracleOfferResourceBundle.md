# OracleOfferResourceBundle


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**quantity** | **int** | Quantity is the quantity of resources in the bundle. | [optional] 
**resource_ids** | **List[str]** | ResourceIDs are the OCIDs of the resources (listing OCIDs for LISTING bundles). Oracle&#39;s wire name is resourceIds; Suger serializes it as resourceIDs. | [optional] 
**type** | **str** | Type is the bundle type, e.g. LISTING. | [optional] 
**unit_of_measurement** | **str** | UnitOfMeasurement is the unit, e.g. CREDITS, INSTANCES, OCPU_PER_HOUR. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_offer_resource_bundle import OracleOfferResourceBundle

# TODO update the JSON string below
json = "{}"
# create an instance of OracleOfferResourceBundle from a JSON string
oracle_offer_resource_bundle_instance = OracleOfferResourceBundle.from_json(json)
# print the JSON string representation of the object
print(OracleOfferResourceBundle.to_json())

# convert the object into a dict
oracle_offer_resource_bundle_dict = oracle_offer_resource_bundle_instance.to_dict()
# create an instance of OracleOfferResourceBundle from a dict
oracle_offer_resource_bundle_from_dict = OracleOfferResourceBundle.from_dict(oracle_offer_resource_bundle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


