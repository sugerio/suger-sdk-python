# AttachFundingApplicationFileRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_base64** | **str** | ContentBase64 is the file&#39;s bytes, base64-encoded, for any other file. | [optional] 
**content_text** | **str** | ContentText is the file&#39;s text, for a CSV. Send exactly one of contentText and contentBase64. | [optional] 
**document_type** | **str** | DocumentType is what the file is to AWS (the FileDetails BusinessUseCase), e.g. \&quot;Proof of Cost\&quot; for a POC request&#39;s AWS pricing calculator export, or \&quot;Marketing Plan\&quot; for an MDF request&#39;s supporting document. One of: Project Plan/Checklist, Innovation Plan, Marketing Plan, Proof of Cost, Assess Analysis Report, Well Architected Review Report, Success Criteria Report, Customer Sign Off Template, Partner Sign Off Template, Customer Satisfaction Survey (CSAT), Migration Capability Review, Other. | 
**file_name** | **str** | FileName is the name AWS shows, letters, digits, &#39;.&#39;, &#39;_&#39; and &#39;-&#39; only, with an extension AWS accepts: csv, pdf, doc, docx, xlsx, pptx, png, jpg, jpeg or svg. Attaching a second file with the same name replaces the first. | 

## Example

```python
from suger_sdk_python.models.attach_funding_application_file_request import AttachFundingApplicationFileRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AttachFundingApplicationFileRequest from a JSON string
attach_funding_application_file_request_instance = AttachFundingApplicationFileRequest.from_json(json)
# print the JSON string representation of the object
print(AttachFundingApplicationFileRequest.to_json())

# convert the object into a dict
attach_funding_application_file_request_dict = attach_funding_application_file_request_instance.to_dict()
# create an instance of AttachFundingApplicationFileRequest from a dict
attach_funding_application_file_request_from_dict = AttachFundingApplicationFileRequest.from_dict(attach_funding_application_file_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


