# AwsMarketplaceCatalogRegionalPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**price** | **str** |  | [optional] 
**region** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_marketplace_catalog_regional_price import AwsMarketplaceCatalogRegionalPrice

# TODO update the JSON string below
json = "{}"
# create an instance of AwsMarketplaceCatalogRegionalPrice from a JSON string
aws_marketplace_catalog_regional_price_instance = AwsMarketplaceCatalogRegionalPrice.from_json(json)
# print the JSON string representation of the object
print(AwsMarketplaceCatalogRegionalPrice.to_json())

# convert the object into a dict
aws_marketplace_catalog_regional_price_dict = aws_marketplace_catalog_regional_price_instance.to_dict()
# create an instance of AwsMarketplaceCatalogRegionalPrice from a dict
aws_marketplace_catalog_regional_price_from_dict = AwsMarketplaceCatalogRegionalPrice.from_dict(aws_marketplace_catalog_regional_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


