# EnrichmentInputSource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_value** | **str** | DefaultValue is a constant used for every record. The UI labels this \&quot;Fixed value\&quot;, never \&quot;Default\&quot; — \&quot;default\&quot; already names the blank-falls-back-to-standard-column behavior, and one word for two things is how a settings page becomes unexplainable. | [optional] 
**source_field** | **str** | SourceField is a CRM field API name, optionally one level of \&quot;Account.\&quot; traversal on a CONTACT mapping. See validateFieldPath for exactly what is permitted and why. | [optional] 

## Example

```python
from suger_sdk_python.models.enrichment_input_source import EnrichmentInputSource

# TODO update the JSON string below
json = "{}"
# create an instance of EnrichmentInputSource from a JSON string
enrichment_input_source_instance = EnrichmentInputSource.from_json(json)
# print the JSON string representation of the object
print(EnrichmentInputSource.to_json())

# convert the object into a dict
enrichment_input_source_dict = enrichment_input_source_instance.to_dict()
# create an instance of EnrichmentInputSource from a dict
enrichment_input_source_from_dict = EnrichmentInputSource.from_dict(enrichment_input_source_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


