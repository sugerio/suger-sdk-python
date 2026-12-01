# OracleMarketplaceBuyer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_name** | **str** | CompanyName is the buyer&#39;s company name. | [optional] 
**primary_contact** | [**OracleContact**](OracleContact.md) | PrimaryContact is the buyer&#39;s primary contact. | [optional] 
**tenancy_ocid** | **str** | TenancyOCID is the buyer&#39;s tenancy OCID (Offer.buyerCompartmentId). | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_marketplace_buyer import OracleMarketplaceBuyer

# TODO update the JSON string below
json = "{}"
# create an instance of OracleMarketplaceBuyer from a JSON string
oracle_marketplace_buyer_instance = OracleMarketplaceBuyer.from_json(json)
# print the JSON string representation of the object
print(OracleMarketplaceBuyer.to_json())

# convert the object into a dict
oracle_marketplace_buyer_dict = oracle_marketplace_buyer_instance.to_dict()
# create an instance of OracleMarketplaceBuyer from a dict
oracle_marketplace_buyer_from_dict = OracleMarketplaceBuyer.from_dict(oracle_marketplace_buyer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


