# SugerOnBehalfConfirmation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **datetime** | ConfirmedAt is when the partner confirmed. | [optional] 
**issued_to_email** | **str** | IssuedToEmail is the recipient the confirmation credential was sent to — the evidence of WHO consented, not merely that some holder submitted. | [optional] 
**state** | [**SugerOnBehalfConfirmationState**](SugerOnBehalfConfirmationState.md) |  | [optional] 
**token_expires_at** | **datetime** | TokenExpiresAt bounds the credential&#39;s lifetime. 15 days, matching the PRM invitation window. | [optional] 
**token_hash** | **str** | TokenHash is the SHA-256 of the opaque credential mailed to the partner. The plaintext token exists only in the email and the URL the partner clicks — it is NEVER persisted, so a database or log leak yields nothing usable. Incoming tokens are hashed and compared in constant time.  Cleared once the confirmation is recorded, and rotated by a resend — that is the revocation lever the design otherwise lacks. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_on_behalf_confirmation import SugerOnBehalfConfirmation

# TODO update the JSON string below
json = "{}"
# create an instance of SugerOnBehalfConfirmation from a JSON string
suger_on_behalf_confirmation_instance = SugerOnBehalfConfirmation.from_json(json)
# print the JSON string representation of the object
print(SugerOnBehalfConfirmation.to_json())

# convert the object into a dict
suger_on_behalf_confirmation_dict = suger_on_behalf_confirmation_instance.to_dict()
# create an instance of SugerOnBehalfConfirmation from a dict
suger_on_behalf_confirmation_from_dict = SugerOnBehalfConfirmation.from_dict(suger_on_behalf_confirmation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


