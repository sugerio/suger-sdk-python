# AwsRenewalAdjustUpliftInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commit_uplifts** | **Dict[str, str]** | CommitUplifts maps contract rate card dimension keys to uplift percentages within the agreement&#39;s range. Commit and usage dimensions can share a key. Supply their uplifts separately. | [optional] 
**dimension_uplifts** | **Dict[str, str]** | DimensionUplifts maps metered usage dimension keys to uplift percentages within the agreement&#39;s range. Supplying either map selects per-dimension pricing and overrides UpliftPercentage. When both maps are empty, UpliftPercentage applies to every line. A renewal payment schedule requires a single uplift. | [optional] 
**publish** | **bool** | Publish releases the repriced renewal offer to the buyer and records the finalized timestamp. Publication is irreversible. The default, false, saves an editable draft without notifying the buyer. | [optional] 
**uplift_percentage** | **str** | UpliftPercentage is the seller&#39;s chosen FLAT uplift within the agreement&#39;s [Min,Max] range, e.g. \&quot;6.00\&quot; — applied uniformly across every pricing line. Used when DimensionUplifts is empty. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_adjust_uplift_input import AwsRenewalAdjustUpliftInput

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalAdjustUpliftInput from a JSON string
aws_renewal_adjust_uplift_input_instance = AwsRenewalAdjustUpliftInput.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalAdjustUpliftInput.to_json())

# convert the object into a dict
aws_renewal_adjust_uplift_input_dict = aws_renewal_adjust_uplift_input_instance.to_dict()
# create an instance of AwsRenewalAdjustUpliftInput from a dict
aws_renewal_adjust_uplift_input_from_dict = AwsRenewalAdjustUpliftInput.from_dict(aws_renewal_adjust_uplift_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


