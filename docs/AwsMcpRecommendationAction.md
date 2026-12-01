# AwsMcpRecommendationAction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action_id** | **str** |  | [optional] 
**action_type** | [**StructsAwsMcpActionType**](StructsAwsMcpActionType.md) |  | [optional] 
**label** | **str** |  | [optional] 
**payload** | **Dict[str, object]** | Payload carries action-specific parameters interpreted by client/backend action handlers. | [optional] 
**permission_key** | **str** | PermissionKey is an optional gate key checked by client before enabling this action. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_mcp_recommendation_action import AwsMcpRecommendationAction

# TODO update the JSON string below
json = "{}"
# create an instance of AwsMcpRecommendationAction from a JSON string
aws_mcp_recommendation_action_instance = AwsMcpRecommendationAction.from_json(json)
# print the JSON string representation of the object
print(AwsMcpRecommendationAction.to_json())

# convert the object into a dict
aws_mcp_recommendation_action_dict = aws_mcp_recommendation_action_instance.to_dict()
# create an instance of AwsMcpRecommendationAction from a dict
aws_mcp_recommendation_action_from_dict = AwsMcpRecommendationAction.from_dict(aws_mcp_recommendation_action_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


