# OpportunityInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | Amount is the opportunity deal value. | [optional] 
**close_date** | **str** | CloseDate is the expected or actual close date (YYYY-MM-DD format). | [optional] 
**created_date** | **str** | CreatedDate is the opportunity creation date in Salesforce (YYYY-MM-DDTHH:MM:SS.000+0000 format). | [optional] 
**currency_iso_code** | **str** | CurrencyIsoCode is the ISO currency code (e.g., \&quot;USD\&quot;, \&quot;EUR\&quot;). | [optional] 
**id** | **str** | ID is the Salesforce opportunity ID. | [optional] 
**name** | **str** | Name is the opportunity name. | [optional] 
**owner_email** | **str** | OwnerEmail is the email of the opportunity owner (from Salesforce User). | [optional] 
**owner_name** | **str** | OwnerName is the name of the opportunity owner (from Salesforce User). | [optional] 
**probability** | **float** | Probability is the likelihood of closing the deal (0-100 percentage). | [optional] 
**stage_name** | **str** | StageName is the current sales stage (e.g., \&quot;Prospecting\&quot;, \&quot;Closed Won\&quot;, \&quot;Closed Lost\&quot;). | [optional] 

## Example

```python
from suger_sdk_python.models.opportunity_info import OpportunityInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OpportunityInfo from a JSON string
opportunity_info_instance = OpportunityInfo.from_json(json)
# print the JSON string representation of the object
print(OpportunityInfo.to_json())

# convert the object into a dict
opportunity_info_dict = opportunity_info_instance.to_dict()
# create an instance of OpportunityInfo from a dict
opportunity_info_from_dict = OpportunityInfo.from_dict(opportunity_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


