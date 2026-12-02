# GcpMarketplaceProductValidationSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**validation_summary_entries** | **List[Dict[str, object]]** | ValidationSummaryEntries holds one entry per issue Google raised against the listing. Entries are Google-defined objects, forwarded as received. | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_product_validation_summary import GcpMarketplaceProductValidationSummary

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplaceProductValidationSummary from a JSON string
gcp_marketplace_product_validation_summary_instance = GcpMarketplaceProductValidationSummary.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplaceProductValidationSummary.to_json())

# convert the object into a dict
gcp_marketplace_product_validation_summary_dict = gcp_marketplace_product_validation_summary_instance.to_dict()
# create an instance of GcpMarketplaceProductValidationSummary from a dict
gcp_marketplace_product_validation_summary_from_dict = GcpMarketplaceProductValidationSummary.from_dict(gcp_marketplace_product_validation_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


