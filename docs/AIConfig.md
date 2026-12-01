# AIConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allow_suger_fallback** | **bool** | AllowSugerFallback is the credential axis, orthogonal to AllowedIntegrations. nil/true (the default) means Suger&#39;s platform key may serve an allowed integration the org has no BYOK for. false means BYOK-only: an allowed integration with no reachable BYOK fails closed. Pointer to distinguish \&quot;unset\&quot; (nil) from \&quot;explicitly false\&quot;; both nil and true mean baseline. Readers must go through AllowsSugerFallback() to honour the nil-means-baseline contract safely. | [optional] 
**allowed_integrations** | [**List[AllowedAIIntegration]**](AllowedAIIntegration.md) | AllowedIntegrations is the ordered allow-list of AI integrations (canonical partner+service pairs) the org&#39;s AI features may use. Empty/nil &#x3D; no restriction (baseline: Suger platform keys + any BYOK). Non-empty &#x3D; AI features may use ONLY these integrations; a resolved connector whose (partner, service) is not on the list fails closed at runtime, regardless of credential source.  ORDER IS PREFERENCE: index 0 is the org-wide default (picker-less features + initial chat selection); later entries are fallbacks in order. Keying on (partner, service) — not a bare provider name — is required because several AI providers share a partner and differ only by service: gemini&#x3D;(GOOGLE,GEMINI), codex&#x3D;(OPENAI,CODEX), claude-code&#x3D;(ANTHROPIC,CLAUDE). | [optional] 

## Example

```python
from suger_sdk_python.models.ai_config import AIConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AIConfig from a JSON string
ai_config_instance = AIConfig.from_json(json)
# print the JSON string representation of the object
print(AIConfig.to_json())

# convert the object into a dict
ai_config_dict = ai_config_instance.to_dict()
# create an instance of AIConfig from a dict
ai_config_from_dict = AIConfig.from_dict(ai_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


