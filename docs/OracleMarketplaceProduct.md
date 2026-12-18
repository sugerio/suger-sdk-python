# OracleMarketplaceProduct


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**headline** | **str** | Headline is the revision&#39;s one-line headline. | [optional] 
**icon_url** | **str** | IconURL is the content URL of the revision&#39;s icon. | [optional] 
**keywords** | **str** | Keywords are the revision&#39;s search keywords, as Oracle stores them (a comma-separated string). | [optional] 
**lifecycle_state** | **str** | LifecycleState is the raw OCI listing lifecycle state, e.g. PUBLISHED. | [optional] 
**listing_id** | **str** | ListingID is the ID of the Marketplace Publisher listing. | [optional] 
**listing_revision_id** | **str** | ListingRevisionID is the OCID of the mirrored listing revision. | [optional] 
**listing_revision_status** | **str** | ListingRevisionStatus is the raw revision status, e.g. PUBLISHED, PUBLISHED_AS_PRIVATE, NEW. | [optional] 
**listing_type** | **str** | ListingType is the listing type, e.g. COMMUNITY, PARTNER, PRIVATE. | [optional] 
**long_description** | **str** | LongDescription is the revision&#39;s long description. | [optional] 
**name** | **str** | Name is the listing display name. | [optional] 
**package_type** | **str** | PackageType is the listing package type, e.g. CONTAINER_IMAGE, HELM_CHART. | [optional] 
**pricing_plans** | [**List[OracleListingPricingPlan]**](OracleListingPricingPlan.md) | PricingPlans are the revision&#39;s pricing plans (OCI application listings only). | [optional] 
**pricing_type** | **str** | PricingType is the raw pricing type of the revision: FREE, BYOL or PAYGO (OCI application listings only). FREE and BYOL listings have no pricing plans. | [optional] 
**short_description** | **str** | ShortDescription is the revision&#39;s short description. | [optional] 
**support_contacts** | [**List[OracleSupportContact]**](OracleSupportContact.md) | SupportContacts are the revision&#39;s support contacts. | [optional] 
**support_links** | [**List[OracleNamedLink]**](OracleNamedLink.md) | SupportLinks are the revision&#39;s support links. | [optional] 
**tagline** | **str** | Tagline is the revision&#39;s tagline. | [optional] 
**usage_information** | **str** | UsageInformation is the revision&#39;s usage instructions. | [optional] 
**version** | [**OracleListingVersion**](OracleListingVersion.md) | Version is the revision&#39;s version details. | [optional] 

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


