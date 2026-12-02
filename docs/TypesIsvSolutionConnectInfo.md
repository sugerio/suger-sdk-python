# TypesIsvSolutionConnectInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contract_vehicle** | **str** | The contract vehicle used for the ISV solution. | [optional] 
**customer_contact_requested** | **bool** | Indicates if a customer contact is requested for this ISV solution. | [optional] 
**delivery_model** | **str** | The delivery model for the ISV solution. | [optional] 
**isv_solution_connect_deal** | **bool** | Indicates if this is an ISV Solution Connect Deal. | [optional] 
**support_level** | **str** | The support level for the ISV solution. | [optional] 

## Example

```python
from suger_sdk_python.models.types_isv_solution_connect_info import TypesIsvSolutionConnectInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesIsvSolutionConnectInfo from a JSON string
types_isv_solution_connect_info_instance = TypesIsvSolutionConnectInfo.from_json(json)
# print the JSON string representation of the object
print(TypesIsvSolutionConnectInfo.to_json())

# convert the object into a dict
types_isv_solution_connect_info_dict = types_isv_solution_connect_info_instance.to_dict()
# create an instance of TypesIsvSolutionConnectInfo from a dict
types_isv_solution_connect_info_from_dict = TypesIsvSolutionConnectInfo.from_dict(types_isv_solution_connect_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


