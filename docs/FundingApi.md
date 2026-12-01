# suger_sdk_python.FundingApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**attach_funding_application_file**](FundingApi.md#attach_funding_application_file) | **POST** /org/{orgId}/fundingApplication/{fundingApplicationId}/file | attach a file to a funding application draft
[**create_funding_application**](FundingApi.md#create_funding_application) | **POST** /org/{orgId}/fundingApplication | create funding application
[**create_funding_application_draft**](FundingApi.md#create_funding_application_draft) | **POST** /org/{orgId}/fundingApplication/draft | save a funding application draft
[**get_funding_application**](FundingApi.md#get_funding_application) | **GET** /org/{orgId}/fundingApplication/{fundingApplicationId} | get funding application
[**list_funding_applications**](FundingApi.md#list_funding_applications) | **GET** /org/{orgId}/fundingApplication | list funding applications
[**list_funding_benefits**](FundingApi.md#list_funding_benefits) | **GET** /org/{orgId}/funding/benefit | list the organization&#39;s funding benefits
[**preview_funding_application_field_mapping**](FundingApi.md#preview_funding_application_field_mapping) | **POST** /org/{orgId}/fundingApplication/fieldMapping/preview | preview funding application field mapping
[**submit_funding_application**](FundingApi.md#submit_funding_application) | **POST** /org/{orgId}/fundingApplication/{fundingApplicationId}/submit | submit a funding application draft to AWS
[**validate_funding_application_payload**](FundingApi.md#validate_funding_application_payload) | **POST** /org/{orgId}/fundingApplication/validate | validate funding application payload


# **attach_funding_application_file**
> FundingApplicationDraftResponse attach_funding_application_file(org_id, funding_application_id, data)

attach a file to a funding application draft

Attach a supporting file to an unsent draft saved by CreateFundingApplicationDraft, sending the file inline: its text in contentText (a CSV) or its bytes base64-encoded in contentBase64 (any other file), never both. Suger stores it as the console's upload does and adds it to the draft's FileDetails; SubmitFundingApplication then sends it to AWS with the request. A POC request needs its AWS pricing calculator: attach the calculator's CSV or PDF export as documentType "Proof of Cost", or instead put the calculator.aws share link in BenefitApplicationDetails.AwsCalculatorUrls through CreateFundingApplicationDraft. An MDF request needs its supporting documents, e.g. documentType "Marketing Plan". fileName takes letters, digits, '.', '_' and '-' and an extension AWS accepts (csv, pdf, doc, docx, xlsx, pptx, png, jpg, jpeg, svg); a file of the same name replaces the earlier one; at most 10 MB. The answer is the draft, with each file named but never its URL, and `errors` listing what is still missing (empty when it is ready to submit). An application that is not an unsent draft answers 409, an unknown id 404, and a bad file 400 with the field `errors`.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.attach_funding_application_file_request import AttachFundingApplicationFileRequest
from suger_sdk_python.models.funding_application_draft_response import FundingApplicationDraftResponse
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    funding_application_id = 'funding_application_id_example' # str | Funding Application ID
    data = suger_sdk_python.AttachFundingApplicationFileRequest() # AttachFundingApplicationFileRequest | The file, inline

    try:
        # attach a file to a funding application draft
        api_response = api_instance.attach_funding_application_file(org_id, funding_application_id, data)
        print("The response of FundingApi->attach_funding_application_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->attach_funding_application_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **funding_application_id** | **str**| Funding Application ID | 
 **data** | [**AttachFundingApplicationFileRequest**](AttachFundingApplicationFileRequest.md)| The file, inline | 

### Return type

[**FundingApplicationDraftResponse**](FundingApplicationDraftResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | The file is invalid |  -  |
**404** | Not found |  -  |
**409** | Not an unsent draft |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_funding_application**
> OperationExecutionDetails create_funding_application(org_id, data)

create funding application

Create an AWS funding application and send it to AWS Partner Central in the same call, or resubmit an existing one. This is the one-step path, for callers whose approval happens before the call; to stage a request for a person to review first, use CreateFundingApplicationDraft and then SubmitFundingApplication. The body is a funding application with `partner` AWS, the AWS benefit application in `info.awsBenefitApplication` (check it with ValidateFundingApplicationPayload first) and the CRM link in `salesforceOpportunityId` or `hubspotDealId`. Without an `id` it creates a new application. With the `id` of an existing one it resubmits it: use this when AWS asked for changes (status ACTION_REQUIRED) or the submission did not complete (status CREATE_FAILED with AWS status PENDING_SUBMISSION), sending the whole application back with the fields corrected. The response is the started submission, whose outcome later shows in the application's status (PENDING_ACCEPTANCE once AWS has it, CREATE_FAILED with errorMessages if AWS refused it). When the organization has the Salesforce funding approval process on, a new application whose `approvalInfo.approvalStatus` is not Approved is held as DRAFT for an approver, and Declined always holds it as DRAFT; the response is then null. Content that fails validation answers 400 with the reasons in `message`, and each field to fix, with its reason, in `info` (a list of `{field, message}`).

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.operation_execution_details import OperationExecutionDetails
from suger_sdk_python.models.orm_funding_application import OrmFundingApplication
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.OrmFundingApplication() # OrmFundingApplication | The funding application to create or resubmit

    try:
        # create funding application
        api_response = api_instance.create_funding_application(org_id, data)
        print("The response of FundingApi->create_funding_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->create_funding_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**OrmFundingApplication**](OrmFundingApplication.md)| The funding application to create or resubmit | 

### Return type

[**OperationExecutionDetails**](OperationExecutionDetails.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_funding_application_draft**
> FundingApplicationDraftResponse create_funding_application_draft(org_id, data)

save a funding application draft

Save an AWS funding application as a draft for a person to review. The draft is not sent to AWS Partner Central: it is stored with status DRAFT and approval status Submitted, whatever approvalInfo the body carries, and SubmitFundingApplication is the call that sends it. Fields still missing or invalid do not block the save; the response lists them in `errors` (empty when the draft is ready to submit), so fill them and call this again with the draft's `id` to update the same draft. The body is a funding application: put the AWS benefit application in `info.awsBenefitApplication` (the `fundingApplication` object that PreviewFundingApplicationFieldMapping returns has that shape) and the CRM link in `salesforceOpportunityId` or `hubspotDealId`. `info.awsBenefitApplication.BenefitId` names the program and is required; an unknown program is rejected with 400 and nothing is saved. Updating an application that is not an unsent draft returns 409; an `id` that names no application returns 404.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.funding_application_draft_response import FundingApplicationDraftResponse
from suger_sdk_python.models.orm_funding_application import OrmFundingApplication
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.OrmFundingApplication() # OrmFundingApplication | The funding application to save as a draft

    try:
        # save a funding application draft
        api_response = api_instance.create_funding_application_draft(org_id, data)
        print("The response of FundingApi->create_funding_application_draft:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->create_funding_application_draft: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**OrmFundingApplication**](OrmFundingApplication.md)| The funding application to save as a draft | 

### Return type

[**FundingApplicationDraftResponse**](FundingApplicationDraftResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | The program is missing or unknown |  -  |
**404** | Not found |  -  |
**409** | Not an unsent draft |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_funding_application**
> OrmFundingApplication get_funding_application(org_id, funding_application_id)

get funding application

Get one AWS funding application by its Suger id, with the fields ListFundingApplications describes: `status`, `approvalInfo`, `externalId`, the CRM links, `errorMessages` from failed submissions, and `info.awsBenefitApplication` with the program, AWS's status and stage, and the program details.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.orm_funding_application import OrmFundingApplication
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    funding_application_id = 'funding_application_id_example' # str | Funding Application ID

    try:
        # get funding application
        api_response = api_instance.get_funding_application(org_id, funding_application_id)
        print("The response of FundingApi->get_funding_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->get_funding_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **funding_application_id** | **str**| Funding Application ID | 

### Return type

[**OrmFundingApplication**](OrmFundingApplication.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_funding_applications**
> CrudListBaseResponseOrmFundingApplication list_funding_applications(org_id, page_size=page_size, page_number=page_number, qs=qs, q=q, ss=ss, s=s)

list funding applications

List the organization's AWS funding applications: requests for funding programs such as MDF, POC, MAP, MPOPP:Grow and MPOPP:Activate, whether filed from the Suger console, Salesforce or HubSpot, or saved as drafts with CreateFundingApplicationDraft. Deleted applications are excluded; results are paginated. Each application carries `status` (DRAFT, PENDING_CREATE, CREATE_FAILED, PENDING_ACCEPTANCE, ACTION_REQUIRED, ACTIVE, REJECTED or CANCELLED), `approvalInfo`, `externalId` (the AWS benefit application id, empty until it reaches AWS Partner Central), `salesforceOpportunityId`, `hubspotDealId`, and `info.awsBenefitApplication` with the program's `BenefitId`, AWS's own `Status` and `Stage`, the program details and `AssociatedResources` (the ACE opportunity it is filed for). To check whether a request already exists for an opportunity before drafting one, filter on that opportunity, e.g. `q=(ilike info.awsBenefitApplication.AssociatedResources "O1234567")`; `q=(= status "DRAFT")` lists the drafts.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_funding_application import CrudListBaseResponseOrmFundingApplication
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Page size (default 20, max 100) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    qs = 'qs_example' # str | Query style: 'json' or 'lisp' (default 'lisp') (optional)
    q = 'q_example' # str | Filter expression in the format specified by qs param (optional)
    ss = 'ss_example' # str | Sort style: 'json' or 'simple' (default 'simple') (optional)
    s = 's_example' # str | Sort expression in the format specified by ss param (optional)

    try:
        # list funding applications
        api_response = api_instance.list_funding_applications(org_id, page_size=page_size, page_number=page_number, qs=qs, q=q, ss=ss, s=s)
        print("The response of FundingApi->list_funding_applications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->list_funding_applications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Page size (default 20, max 100) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **qs** | **str**| Query style: &#39;json&#39; or &#39;lisp&#39; (default &#39;lisp&#39;) | [optional] 
 **q** | **str**| Filter expression in the format specified by qs param | [optional] 
 **ss** | **str**| Sort style: &#39;json&#39; or &#39;simple&#39; (default &#39;simple&#39;) | [optional] 
 **s** | **str**| Sort expression in the format specified by ss param | [optional] 

### Return type

[**CrudListBaseResponseOrmFundingApplication**](CrudListBaseResponseOrmFundingApplication.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_funding_benefits**
> List[FundingBenefit] list_funding_benefits(org_id, program=program)

list the organization's funding benefits

List the AWS benefit wallets this organization holds — the funding AWS has set aside for it, and how much of each is left. One entry per wallet, with its program (MDF, POC, MAP, ISVWMP, MPOPP:Grow, MPOPP:Activate, PIF:SCA GenAI POC or PIF:SCA GenAI MDF), status, currency, start and expiry, and the amounts its fulfillment type carries: a consumable allocation reports allocated, utilized and remaining, a credit allocation reports allocated and issued, and a disbursement reports what was paid out. Per-application drawdowns — cash claims and credit issued against a funding application — draw on a wallet already listed and are not returned; access-type (non-monetary) allocations are not listed either. Read the fulfillmentType field to know which amounts apply. Narrow with the program parameter, to one program or to a family: MPOPP covers both MPOPP programs and PIF both PIF programs. These are balances, not approvals: spending a benefit against a deal is a separate funding application.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.funding_benefit import FundingBenefit
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    program = 'program_example' # str | Filter by funding program (e.g. MAP, POC, MPOPP:Grow) or by family (MPOPP, PIF), case-insensitive (optional)

    try:
        # list the organization's funding benefits
        api_response = api_instance.list_funding_benefits(org_id, program=program)
        print("The response of FundingApi->list_funding_benefits:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->list_funding_benefits: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **program** | **str**| Filter by funding program (e.g. MAP, POC, MPOPP:Grow) or by family (MPOPP, PIF), case-insensitive | [optional] 

### Return type

[**List[FundingBenefit]**](FundingBenefit.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preview_funding_application_field_mapping**
> StructsFundingApplicationFieldMappingPreviewResponse preview_funding_application_field_mapping(org_id, data)

preview funding application field mapping

Prefill an AWS benefit application from one CRM opportunity, using the field mapping the organization configured in the Suger console for that program. Pass the Salesforce opportunity id or HubSpot deal id in `crmOpportunityID`, and in `contextKey` the CRM (`crmPartner`: SALESFORCE or HUBSPOT), `cloudPartner` AWS, and the `programType` (MDF, POC, MAP, Misc for ISV Workload Migration, MPOPP Grow, MPOPP Activate, PIF:SCA GenAI POC or PIF:SCA GenAI MDF) and `fundingType` (CASH or CREDITS) of a configured mapping; with no mapping configured for that combination it answers 404. When the opportunity is linked to an approved AWS co-sell referral, the referral's ACE opportunity id is filled in too. Nothing is saved: pass `result.fundingApplication` as `info.awsBenefitApplication` to CreateFundingApplicationDraft. `result.mappingErrors` lists fields the mapping could not fill, and `result.warnings` notes such as a missing linked referral.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.structs_funding_application_field_mapping_preview_request import StructsFundingApplicationFieldMappingPreviewRequest
from suger_sdk_python.models.structs_funding_application_field_mapping_preview_response import StructsFundingApplicationFieldMappingPreviewResponse
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.StructsFundingApplicationFieldMappingPreviewRequest() # StructsFundingApplicationFieldMappingPreviewRequest | RequestBody

    try:
        # preview funding application field mapping
        api_response = api_instance.preview_funding_application_field_mapping(org_id, data)
        print("The response of FundingApi->preview_funding_application_field_mapping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->preview_funding_application_field_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**StructsFundingApplicationFieldMappingPreviewRequest**](StructsFundingApplicationFieldMappingPreviewRequest.md)| RequestBody | 

### Return type

[**StructsFundingApplicationFieldMappingPreviewResponse**](StructsFundingApplicationFieldMappingPreviewResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **submit_funding_application**
> OperationExecutionDetails submit_funding_application(org_id, funding_application_id)

submit a funding application draft to AWS

Send a draft saved by CreateFundingApplicationDraft to AWS Partner Central. Call it only after a person has approved the draft: it records the approval (approval status Approved), moves the application to PENDING_CREATE and starts the submission, whose outcome later shows in the application's status (PENDING_ACCEPTANCE once AWS has it, CREATE_FAILED with errorMessages if AWS refused it). The draft is validated again first; while fields are missing it answers 400 with the field `errors` and the draft stays as it was. An application that is not an unsent draft, is already on AWS Partner Central, or was declined by an approver answers 409, as does a second submit of the same draft.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.operation_execution_details import OperationExecutionDetails
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    funding_application_id = 'funding_application_id_example' # str | Funding Application ID

    try:
        # submit a funding application draft to AWS
        api_response = api_instance.submit_funding_application(org_id, funding_application_id)
        print("The response of FundingApi->submit_funding_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->submit_funding_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **funding_application_id** | **str**| Funding Application ID | 

### Return type

[**OperationExecutionDetails**](OperationExecutionDetails.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | The draft still has field errors |  -  |
**404** | Not found |  -  |
**409** | Not an unsent draft |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_funding_application_payload**
> StructsValidateFundingApplicationResponse validate_funding_application_payload(org_id, data)

validate funding application payload

Check an AWS benefit application against the rules AWS Partner Central applies on submission, without saving or sending anything. Put the benefit application (the shape of a funding application's `info.awsBenefitApplication`, or the `fundingApplication` object PreviewFundingApplicationFieldMapping returns) in the body's `fundingApplication`. The response lists each field AWS would reject, with the reason, in `errors`; an empty list means it is ready to submit.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.structs_validate_funding_application_request import StructsValidateFundingApplicationRequest
from suger_sdk_python.models.structs_validate_funding_application_response import StructsValidateFundingApplicationResponse
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.FundingApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.StructsValidateFundingApplicationRequest() # StructsValidateFundingApplicationRequest | RequestBody

    try:
        # validate funding application payload
        api_response = api_instance.validate_funding_application_payload(org_id, data)
        print("The response of FundingApi->validate_funding_application_payload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FundingApi->validate_funding_application_payload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**StructsValidateFundingApplicationRequest**](StructsValidateFundingApplicationRequest.md)| RequestBody | 

### Return type

[**StructsValidateFundingApplicationResponse**](StructsValidateFundingApplicationResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

