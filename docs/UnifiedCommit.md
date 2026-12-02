# UnifiedCommit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_frequency** | [**UnifiedTerm**](UnifiedTerm.md) |  | [optional] 
**contract_duration** | [**UnifiedTerm**](UnifiedTerm.md) |  | [optional] 
**key** | **str** | Key locates AWS commits. Quantity is ignored by update-pricing; new AWS commits are not supported here. | [optional] 
**payment_option** | [**UnifiedTerm**](UnifiedTerm.md) | Azure-only locator fields used when multiple recurrent prices share the same billing term. | [optional] 
**quantity** | **int** |  | [optional] 
**rate** | **float** | AWS commit rate / Azure recurrentPrice (PricePerPaymentInUsd) | [optional] 
**term** | [**UnifiedTerm**](UnifiedTerm.md) | Term is the billing term and is part of the locator. AWS -&gt; the commit/contract duration. Azure -&gt; matched against recurrentPrice.billingTerm. | [optional] 

## Example

```python
from suger_sdk_python.models.unified_commit import UnifiedCommit

# TODO update the JSON string below
json = "{}"
# create an instance of UnifiedCommit from a JSON string
unified_commit_instance = UnifiedCommit.from_json(json)
# print the JSON string representation of the object
print(UnifiedCommit.to_json())

# convert the object into a dict
unified_commit_dict = unified_commit_instance.to_dict()
# create an instance of UnifiedCommit from a dict
unified_commit_from_dict = UnifiedCommit.from_dict(unified_commit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


