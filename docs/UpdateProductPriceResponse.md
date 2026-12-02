# UpdateProductPriceResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation_id** | **str** | OperationId is the workflow id; poll it via GetOperationV2. | [optional] 
**results** | [**List[UnifiedPriceResult]**](UnifiedPriceResult.md) | Results lists, per submitted item, whether it was matched (UPDATE) or newly created (CREATE). | [optional] 
**status** | **str** | Status of the request at submission time. | [optional] 

## Example

```python
from suger_sdk_python.models.update_product_price_response import UpdateProductPriceResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateProductPriceResponse from a JSON string
update_product_price_response_instance = UpdateProductPriceResponse.from_json(json)
# print the JSON string representation of the object
print(UpdateProductPriceResponse.to_json())

# convert the object into a dict
update_product_price_response_dict = update_product_price_response_instance.to_dict()
# create an instance of UpdateProductPriceResponse from a dict
update_product_price_response_from_dict = UpdateProductPriceResponse.from_dict(update_product_price_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


