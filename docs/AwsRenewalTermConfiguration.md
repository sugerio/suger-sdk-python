# AwsRenewalTermConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enable_auto_renew** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_term_configuration import AwsRenewalTermConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalTermConfiguration from a JSON string
aws_renewal_term_configuration_instance = AwsRenewalTermConfiguration.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalTermConfiguration.to_json())

# convert the object into a dict
aws_renewal_term_configuration_dict = aws_renewal_term_configuration_instance.to_dict()
# create an instance of AwsRenewalTermConfiguration from a dict
aws_renewal_term_configuration_from_dict = AwsRenewalTermConfiguration.from_dict(aws_renewal_term_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


