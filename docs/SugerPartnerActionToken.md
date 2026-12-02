# SugerPartnerActionToken


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**consumed_at** | **datetime** | ConsumedAt is when the action was performed. Retained after TokenHash is cleared so a repeat click can be answered \&quot;already done\&quot; rather than \&quot;invalid\&quot;. | [optional] 
**issued_to_email** | **str** | IssuedToEmail is the recipient the credential was sent to — evidence of WHO acted, not merely that some holder submitted. | [optional] 
**subject_id** | **str** | SubjectID pins a credential to the specific thing it was issued to act on when the row alone is too coarse — an APPROVE_TERMS grant carries the ProposalID of the commission change the email described, so a link mailed for proposal A cannot approve a proposal B that superseded it. Empty for actions whose subject IS the row (accept, close). | [optional] 
**token_expires_at** | **datetime** | TokenExpiresAt bounds the credential&#39;s lifetime. | [optional] 
**token_hash** | **str** | TokenHash is the SHA-256 of the opaque credential mailed to the partner. The credential itself is never stored and never returned by the API — only this hash is, and it cannot be used to perform the action. Cleared on use, so a forwarded email cannot be replayed. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_partner_action_token import SugerPartnerActionToken

# TODO update the JSON string below
json = "{}"
# create an instance of SugerPartnerActionToken from a JSON string
suger_partner_action_token_instance = SugerPartnerActionToken.from_json(json)
# print the JSON string representation of the object
print(SugerPartnerActionToken.to_json())

# convert the object into a dict
suger_partner_action_token_dict = suger_partner_action_token_instance.to_dict()
# create an instance of SugerPartnerActionToken from a dict
suger_partner_action_token_from_dict = SugerPartnerActionToken.from_dict(suger_partner_action_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


