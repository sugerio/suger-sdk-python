# SugerPublicRegistration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribution_role** | **str** | AttributionRole is the role the partner picked on the form (\&quot;sourced\&quot; / \&quot;influenced\&quot; / \&quot;transacted\&quot;), empty when it picked none. The partner&#39;s copy, written once the partner exists, claims it; none is no claim. | [optional] 
**invitation_id** | **str** | InvitationID is the held PartnerInvitation raised for this submission, so accepting the co-sell can mark it accepted too. | [optional] 
**registered_at** | **datetime** | RegisteredAt is when the public form was submitted. | [optional] 
**submitter_email** | **str** | SubmitterEmail / SubmitterName identify who registered the deal via the public form (the partner-side contact). Display + audit only. | [optional] 
**submitter_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_public_registration import SugerPublicRegistration

# TODO update the JSON string below
json = "{}"
# create an instance of SugerPublicRegistration from a JSON string
suger_public_registration_instance = SugerPublicRegistration.from_json(json)
# print the JSON string representation of the object
print(SugerPublicRegistration.to_json())

# convert the object into a dict
suger_public_registration_dict = suger_public_registration_instance.to_dict()
# create an instance of SugerPublicRegistration from a dict
suger_public_registration_from_dict = SugerPublicRegistration.from_dict(suger_public_registration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


