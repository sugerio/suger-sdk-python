# PartnerContactCollaborationScore


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ai_delta_score** | **float** | AIDeltaScore is the AI calibration delta in the range [-25, +25]. | [optional] 
**ai_rationale** | **str** | AIRationale is a one-line holistic explanation produced by Layer 2. It is the single string the UI surfaces to explain the score. | [optional] 
**base_score** | **float** | BaseScore is the rule-based component computed nightly: 0.30·reviewLayer + 0.70·referralBase, clamped to 0..100. | [optional] 
**final_score** | **float** | FinalScore &#x3D; clamp(BaseScore + AIDeltaScore, 0, 100). This is the value surfaced to read consumers. | [optional] 
**last_update_time** | **str** | LastUpdateTime is when this struct was last (re)written by Layer 2. | [optional] 

## Example

```python
from suger_sdk_python.models.partner_contact_collaboration_score import PartnerContactCollaborationScore

# TODO update the JSON string below
json = "{}"
# create an instance of PartnerContactCollaborationScore from a JSON string
partner_contact_collaboration_score_instance = PartnerContactCollaborationScore.from_json(json)
# print the JSON string representation of the object
print(PartnerContactCollaborationScore.to_json())

# convert the object into a dict
partner_contact_collaboration_score_dict = partner_contact_collaboration_score_instance.to_dict()
# create an instance of PartnerContactCollaborationScore from a dict
partner_contact_collaboration_score_from_dict = PartnerContactCollaborationScore.from_dict(partner_contact_collaboration_score_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


