# GcpMarketplaceProductTermsSpec


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**eula_uri** | **str** |  | [optional] 
**inline_eula** | **object** | The inline EULA, untyped, as GCP returns it. | [optional] 
**standard_eula** | **object** | The standard EULA, untyped, as GCP returns it. | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_product_terms_spec import GcpMarketplaceProductTermsSpec

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplaceProductTermsSpec from a JSON string
gcp_marketplace_product_terms_spec_instance = GcpMarketplaceProductTermsSpec.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplaceProductTermsSpec.to_json())

# convert the object into a dict
gcp_marketplace_product_terms_spec_dict = gcp_marketplace_product_terms_spec_instance.to_dict()
# create an instance of GcpMarketplaceProductTermsSpec from a dict
gcp_marketplace_product_terms_spec_from_dict = GcpMarketplaceProductTermsSpec.from_dict(gcp_marketplace_product_terms_spec_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


