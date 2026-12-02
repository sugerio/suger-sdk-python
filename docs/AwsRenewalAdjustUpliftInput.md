# AwsRenewalAdjustUpliftInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commit_uplifts** | **Dict[str, str]** | CommitUplifts sets a DIFFERENT uplift per COMMIT dimension (contract rate card) — per-dimension mode, FR-024: the commit key -&gt; its uplift percentage, each within [Min,Max]. Kept separate from DimensionUplifts because a commit and a usage dimension can share the same key, so one flat map would be ambiguous. | [optional] 
**dimension_uplifts** | **Dict[str, str]** | DimensionUplifts sets a DIFFERENT uplift per USAGE/metering dimension — per-dimension mode, FR-024: the usage dimension key -&gt; its uplift percentage, each within [Min,Max]. A renewable offer may carry both commit and usage dimensions with real rates (eligibility gates only on commits &gt; 0; usage dimensions coexist), and both are individually adjustable. A non-empty CommitUplifts or DimensionUplifts selects per-dimension mode and overrides UpliftPercentage; both empty is flat mode (UpliftPercentage applied uniformly across all lines). Per-dimension mode is offered only when the offer has no renewal payment schedule (the schedule needs one blended factor). | [optional] 
**publish** | **bool** | Publish distinguishes the two adjust intents (FR-021): false saves an editable draft (the repriced renewal offer stays in Draft, the buyer is not notified); true publishes it (released to the buyer — irreversible) and records the finalized timestamp. | [optional] 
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


