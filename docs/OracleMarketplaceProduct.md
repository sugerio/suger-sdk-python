# OracleMarketplaceProduct


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lifecycle_state** | **str** | LifecycleState is the raw OCI listing lifecycle state, e.g. PUBLISHED. | [optional] 
**listing_id** | **str** | ListingID is the ID of the Marketplace Publisher listing. | [optional] 
**listing_type** | **str** | ListingType is the listing type, e.g. COMMUNITY, PARTNER, PRIVATE. | [optional] 
**name** | **str** | Name is the listing display name. | [optional] 
**package_type** | **str** | PackageType is the listing package type, e.g. CONTAINER_IMAGE, HELM_CHART. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_marketplace_product import OracleMarketplaceProduct

# TODO update the JSON string below
json = "{}"
# create an instance of OracleMarketplaceProduct from a JSON string
oracle_marketplace_product_instance = OracleMarketplaceProduct.from_json(json)
# print the JSON string representation of the object
print(OracleMarketplaceProduct.to_json())

# convert the object into a dict
oracle_marketplace_product_dict = oracle_marketplace_product_instance.to_dict()
# create an instance of OracleMarketplaceProduct from a dict
oracle_marketplace_product_from_dict = OracleMarketplaceProduct.from_dict(oracle_marketplace_product_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


