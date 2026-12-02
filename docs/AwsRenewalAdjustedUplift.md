# AwsRenewalAdjustedUplift


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adjusted_at** | **str** | When the adjustment was applied. | [optional] 
**adjusted_by** | [**LastModifiedBy**](LastModifiedBy.md) | Who applied it (audit; not shown in the UI). | [optional] 
**finalized_at** | **str** | FinalizedAt is set once the renewal uplift can no longer change — either the seller published a draft (US8) or AWS emitted RenewalTermsFinalized. Nil means the uplift is still a draft. Lives on MetaInfo, survives buyer sync, and needs no DB migration (data-model Entity: FinalizedAt). | [optional] 
**percentage** | **str** | Deprecated: no longer written. The authoritative uplift is per-line on the repriced renewal offer (a scalar cannot represent per-dimension pricing; in per-dimension mode this only ever held the flat fallback/default, which was misleading). Kept for back-compat with already-stored records and to avoid an SDK regen; no code reads it. Remove in a dedicated schema change. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_adjusted_uplift import AwsRenewalAdjustedUplift

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalAdjustedUplift from a JSON string
aws_renewal_adjusted_uplift_instance = AwsRenewalAdjustedUplift.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalAdjustedUplift.to_json())

# convert the object into a dict
aws_renewal_adjusted_uplift_dict = aws_renewal_adjusted_uplift_instance.to_dict()
# create an instance of AwsRenewalAdjustedUplift from a dict
aws_renewal_adjusted_uplift_from_dict = AwsRenewalAdjustedUplift.from_dict(aws_renewal_adjusted_uplift_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


