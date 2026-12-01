# ProductDefaultOfferValues


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attach_standard_contract** | **bool** | AttachStandardContract toggles the \&quot;attach standard contract\&quot; behavior on the GCP private-offer form (corresponds to the form&#39;s attachEula/attachEulaType&#x3D;SCMP). | [optional] 
**deal_type** | [**GcpMarketplaceOfferDealType**](GcpMarketplaceOfferDealType.md) | DealType is the GCP offer deal type. Empty/OFFER_DEAL_TYPE_UNSPECIFIED means \&quot;New\&quot;. | [optional] 
**eula_type** | [**EulaType**](EulaType.md) | EulaType selects between SCMP (standard) and CUSTOM EULA for GCP private offers. | [optional] 
**eula_url** | **str** | EulaUrl is required when EulaType is CUSTOM; ignored otherwise. | [optional] 
**plan_name** | **str** | PlanName maps to GcpMarketplaceProductPurchaseOptionSpec.Name on the product. Resolved against product catalog at apply time to recover the full plan object. | [optional] 
**usage_plan_price_model** | [**GcpMarketplaceUsagePlanPriceModel**](GcpMarketplaceUsagePlanPriceModel.md) | UsagePlanPriceModel is the GCP usage-plan price model. Only relevant when the selected plan is USAGE-based. | [optional] 

## Example

```python
from suger_sdk_python.models.product_default_offer_values import ProductDefaultOfferValues

# TODO update the JSON string below
json = "{}"
# create an instance of ProductDefaultOfferValues from a JSON string
product_default_offer_values_instance = ProductDefaultOfferValues.from_json(json)
# print the JSON string representation of the object
print(ProductDefaultOfferValues.to_json())

# convert the object into a dict
product_default_offer_values_dict = product_default_offer_values_instance.to_dict()
# create an instance of ProductDefaultOfferValues from a dict
product_default_offer_values_from_dict = ProductDefaultOfferValues.from_dict(product_default_offer_values_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


