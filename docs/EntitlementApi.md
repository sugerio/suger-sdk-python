# suger_sdk_python.EntitlementApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_entitlement_credit**](EntitlementApi.md#add_entitlement_credit) | **POST** /org/{orgId}/entitlement/{entitlementId}/addCredit | add entitlement credit
[**adjust_entitlement_renewal_uplift**](EntitlementApi.md#adjust_entitlement_renewal_uplift) | **POST** /org/{orgId}/entitlement/{entitlementId}/renewal/adjustUplift | Adjust the renewal uplift for an entitlement
[**apply_addon_to_entitlement**](EntitlementApi.md#apply_addon_to_entitlement) | **POST** /org/{orgId}/entitlement/{entitlementId}/addon | apply addon to entitlement
[**approve_entitlement**](EntitlementApi.md#approve_entitlement) | **POST** /org/{orgId}/entitlement/{entitlementId}/approve | approve entitlement
[**cancel_entitlement**](EntitlementApi.md#cancel_entitlement) | **POST** /org/{orgId}/entitlement/{entitlementId}/cancel | cancel entitlement
[**create_billing_refund_requests**](EntitlementApi.md#create_billing_refund_requests) | **POST** /org/{orgId}/entitlement/{entitlementId}/refund | create billing refund requests
[**create_entitlement**](EntitlementApi.md#create_entitlement) | **POST** /org/{orgId}/entitlement | create entitlement
[**delete_entitlement_term**](EntitlementApi.md#delete_entitlement_term) | **DELETE** /org/{orgId}/entitlement/{entitlementId}/entitlementTerm/{entitlementTermId} | delete entitlement term
[**divide_entitlement_commit**](EntitlementApi.md#divide_entitlement_commit) | **POST** /org/{orgId}/entitlement/{entitlementId}/divideCommit | divide entitlement commit
[**get_entitlement**](EntitlementApi.md#get_entitlement) | **GET** /org/{orgId}/entitlement/{entitlementId} | get entitlement
[**get_entitlement_pdf**](EntitlementApi.md#get_entitlement_pdf) | **GET** /org/{orgId}/entitlement/{entitlementId}/pdf | get entitlement agreement PDF
[**get_entitlement_renewal_draft_offer**](EntitlementApi.md#get_entitlement_renewal_draft_offer) | **GET** /org/{orgId}/entitlement/{entitlementId}/renewal/draftOffer | Get the draft renewal offer for an entitlement
[**get_entitlement_term**](EntitlementApi.md#get_entitlement_term) | **GET** /org/{orgId}/entitlement/{entitlementId}/entitlementTerm/{entitlementTermId} | get entitlement term
[**list_billing_refund_invoices**](EntitlementApi.md#list_billing_refund_invoices) | **GET** /org/{orgId}/entitlement/{entitlementId}/refund/invoice | list refundable invoices
[**list_billing_refund_requests**](EntitlementApi.md#list_billing_refund_requests) | **GET** /org/{orgId}/entitlement/{entitlementId}/refund | list billing refund requests
[**list_entitlement_cancellation_requests**](EntitlementApi.md#list_entitlement_cancellation_requests) | **GET** /org/{orgId}/entitlement/{entitlementId}/cancel | list entitlement cancellation requests
[**list_entitlement_terms**](EntitlementApi.md#list_entitlement_terms) | **GET** /org/{orgId}/entitlement/{entitlementId}/entitlementTerm | list entitlement terms
[**list_entitlements**](EntitlementApi.md#list_entitlements) | **GET** /org/{orgId}/entitlement | list entitlements
[**opt_out_entitlement_renewal**](EntitlementApi.md#opt_out_entitlement_renewal) | **POST** /org/{orgId}/entitlement/{entitlementId}/renewal/optOut | Opt out of auto-renewal for an entitlement
[**query_entitlements**](EntitlementApi.md#query_entitlements) | **GET** /org/{orgId}/entitlement/query | query entitlements
[**schedule_entitlement_cancellation**](EntitlementApi.md#schedule_entitlement_cancellation) | **POST** /org/{orgId}/entitlement/{entitlementId}/scheduleCancellation | schedule entitlement cancellation
[**unschedule_entitlement_cancellation**](EntitlementApi.md#unschedule_entitlement_cancellation) | **POST** /org/{orgId}/entitlement/{entitlementId}/unscheduleCancellation | unschedule entitlement cancellation
[**update_entitlement_meta_info**](EntitlementApi.md#update_entitlement_meta_info) | **PATCH** /org/{orgId}/entitlement/{entitlementId}/metaInfo | update entitlement meta info
[**update_entitlement_name**](EntitlementApi.md#update_entitlement_name) | **PATCH** /org/{orgId}/entitlement/{entitlementId}/entitlementName | update entitlement name
[**update_entitlement_price_model**](EntitlementApi.md#update_entitlement_price_model) | **PATCH** /org/{orgId}/entitlement/{entitlementId}/priceModel | update entitlement price model
[**update_entitlement_seat**](EntitlementApi.md#update_entitlement_seat) | **PATCH** /org/{orgId}/entitlement/{entitlementId}/seat | update seat for the active AZURE subscription
[**withdraw_entitlement_cancellation_request**](EntitlementApi.md#withdraw_entitlement_cancellation_request) | **POST** /org/{orgId}/entitlement/{entitlementId}/cancel/withdraw | withdraw entitlement cancellation request


# **add_entitlement_credit**
> AddEntitlementCreditResponse add_entitlement_credit(org_id, entitlement_id, data)

add entitlement credit

Add the credit amount to the given Entitlement. The credit amount is accumulated & saved in the current Entitlement Term of the given Entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.add_entitlement_credit_params import AddEntitlementCreditParams
from suger_sdk_python.models.add_entitlement_credit_response import AddEntitlementCreditResponse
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.AddEntitlementCreditParams() # AddEntitlementCreditParams | RequestBody

    try:
        # add entitlement credit
        api_response = api_instance.add_entitlement_credit(org_id, entitlement_id, data)
        print("The response of EntitlementApi->add_entitlement_credit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->add_entitlement_credit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**AddEntitlementCreditParams**](AddEntitlementCreditParams.md)| RequestBody | 

### Return type

[**AddEntitlementCreditResponse**](AddEntitlementCreditResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request Error |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **adjust_entitlement_renewal_uplift**
> WorkloadEntitlement adjust_entitlement_renewal_uplift(org_id, entitlement_id, body)

Adjust the renewal uplift for an entitlement

Reprice the pending renewal offer to a seller-chosen in-range uplift (AWS). Runs asynchronously; returns the entitlement.

### Example


```python
import suger_sdk_python
from suger_sdk_python.models.aws_renewal_adjust_uplift_input import AwsRenewalAdjustUpliftInput
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)


# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    body = suger_sdk_python.AwsRenewalAdjustUpliftInput() # AwsRenewalAdjustUpliftInput | Chosen uplift percentage

    try:
        # Adjust the renewal uplift for an entitlement
        api_response = api_instance.adjust_entitlement_renewal_uplift(org_id, entitlement_id, body)
        print("The response of EntitlementApi->adjust_entitlement_renewal_uplift:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->adjust_entitlement_renewal_uplift: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **body** | [**AwsRenewalAdjustUpliftInput**](AwsRenewalAdjustUpliftInput.md)| Chosen uplift percentage | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **apply_addon_to_entitlement**
> WorkloadEntitlement apply_addon_to_entitlement(org_id, entitlement_id, data)

apply addon to entitlement

Apply one billing addon to the given Entitlement. The entitlement status must be ACTIVE.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.billing_addon_record import BillingAddonRecord
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.BillingAddonRecord() # BillingAddonRecord | RequestBody

    try:
        # apply addon to entitlement
        api_response = api_instance.apply_addon_to_entitlement(org_id, entitlement_id, data)
        print("The response of EntitlementApi->apply_addon_to_entitlement:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->apply_addon_to_entitlement: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**BillingAddonRecord**](BillingAddonRecord.md)| RequestBody | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entitlement |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **approve_entitlement**
> WorkloadEntitlement approve_entitlement(org_id, entitlement_id)

approve entitlement

Approve the given Entitlement. Only applicable to the Azure or GCP Entitlements with the status of "PENDING_START". Return 200 if the entitlement is already active.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # approve entitlement
        api_response = api_instance.approve_entitlement(org_id, entitlement_id)
        print("The response of EntitlementApi->approve_entitlement:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->approve_entitlement: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **cancel_entitlement**
> WorkloadEntitlement cancel_entitlement(org_id, entitlement_id, data=data)

cancel entitlement

Cancel the active subscription. Azure cancels immediately (no body); AWS submits a cancellation request and requires a JSON body with reasonCode.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.entitlement_cancellation_request_input import EntitlementCancellationRequestInput
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.EntitlementCancellationRequestInput() # EntitlementCancellationRequestInput | Cancellation request body — reasonCode is required for AWS entitlements; ignored for Azure (optional)

    try:
        # cancel entitlement
        api_response = api_instance.cancel_entitlement(org_id, entitlement_id, data=data)
        print("The response of EntitlementApi->cancel_entitlement:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->cancel_entitlement: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**EntitlementCancellationRequestInput**](EntitlementCancellationRequestInput.md)| Cancellation request body — reasonCode is required for AWS entitlements; ignored for Azure | [optional] 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | the canceled Entitlement |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_billing_refund_requests**
> List[OrmBillingRefundRequest] create_billing_refund_requests(org_id, entitlement_id, data)

create billing refund requests

Request AWS Marketplace refunds (billing adjustments) on invoices of an AWS entitlement. Each item refunds part or all of one invoice; call ListBillingRefundInvoices first to find the invoices and the most each one allows.

- `items`: 1 to 5 entries, each with `originalInvoiceId` and `adjustmentAmount` (greater than 0, before tax, and no more than the invoice's `maxAdjustmentAmount`). `agreementId` names the billing term the invoice belongs to; omit it for the current term. `currencyCode` defaults to the entitlement's currency. The same invoice id may appear under two different billing terms, but not twice under one.
- `reasonCode` (required): one of INCORRECT_TERMS_ACCEPTED, INCORRECT_METERING, TEST_ENVIRONMENT_CHARGES, ALTERNATIVE_PROCUREMENT_CHANNEL, UNINTENDED_RENEWAL, BUYER_DISSATISFACTION, OTHER.
- `description`: required when `reasonCode` is OTHER; at most 500 characters of letters, digits, spaces, line breaks and `-`, `!`, `?`, `.`.

An AWS entitlement can be adjusted whatever its status, including a cancelled or expired agreement; AWS decides per invoice, and a request AWS refuses ends SUBMIT_FAILED or FAILED, with AWS's message when AWS gives one. A deleted entitlement returns 404. Invoices issued by AWS EMEA SARL (`kycRefundRestricted` in ListBillingRefundInvoices) are rejected: AWS requires a KYC-verified user with MFA, so adjust them in the AWS Marketplace console. An invoice that already has an adjustment in progress is rejected too.

The call returns the created requests in status DRAFT and submits them to AWS in the background. Read their progress with ListBillingRefundRequests: PENDING_SUBMIT, then PENDING once AWS accepts the request (or SUBMIT_FAILED), then COMPLETED or FAILED. A refund AWS has processed cannot be undone.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.create_billing_refund_requests_request import CreateBillingRefundRequestsRequest
from suger_sdk_python.models.orm_billing_refund_request import OrmBillingRefundRequest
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.CreateBillingRefundRequestsRequest() # CreateBillingRefundRequestsRequest | RequestBody

    try:
        # create billing refund requests
        api_response = api_instance.create_billing_refund_requests(org_id, entitlement_id, data)
        print("The response of EntitlementApi->create_billing_refund_requests:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->create_billing_refund_requests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**CreateBillingRefundRequestsRequest**](CreateBillingRefundRequestsRequest.md)| RequestBody | 

### Return type

[**List[OrmBillingRefundRequest]**](OrmBillingRefundRequest.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Created billing refund requests |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_entitlement**
> WorkloadEntitlement create_entitlement(org_id, data)

create entitlement

Create a new entitlement for the given buyer & offer. Only applicable to non cloud billing partners.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.create_entitlement_params import CreateEntitlementParams
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.CreateEntitlementParams() # CreateEntitlementParams | RequestBody

    try:
        # create entitlement
        api_response = api_instance.create_entitlement(org_id, data)
        print("The response of EntitlementApi->create_entitlement:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->create_entitlement: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**CreateEntitlementParams**](CreateEntitlementParams.md)| RequestBody | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_entitlement_term**
> str delete_entitlement_term(org_id, entitlement_id, entitlement_term_id)

delete entitlement term

Delete the entitlement term by the given entitlement ID and entitlement term ID. Only allow to delete the divided entitlement term.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    entitlement_term_id = 'entitlement_term_id_example' # str | Entitlement Term ID

    try:
        # delete entitlement term
        api_response = api_instance.delete_entitlement_term(org_id, entitlement_id, entitlement_term_id)
        print("The response of EntitlementApi->delete_entitlement_term:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->delete_entitlement_term: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **entitlement_term_id** | **str**| Entitlement Term ID | 

### Return type

**str**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **divide_entitlement_commit**
> str divide_entitlement_commit(org_id, entitlement_id, data)

divide entitlement commit

Divide the commit equally from the given entitlement into sub entitlement terms based on the given time periods.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.divide_entitlement_commit_params import DivideEntitlementCommitParams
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.DivideEntitlementCommitParams() # DivideEntitlementCommitParams | RequestBody

    try:
        # divide entitlement commit
        api_response = api_instance.divide_entitlement_commit(org_id, entitlement_id, data)
        print("The response of EntitlementApi->divide_entitlement_commit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->divide_entitlement_commit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**DivideEntitlementCommitParams**](DivideEntitlementCommitParams.md)| RequestBody | 

### Return type

**str**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entitlement**
> WorkloadEntitlement get_entitlement(org_id, entitlement_id)

get entitlement

Get the entitlement by ID.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # get entitlement
        api_response = api_instance.get_entitlement(org_id, entitlement_id)
        print("The response of EntitlementApi->get_entitlement:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->get_entitlement: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entitlement_pdf**
> str get_entitlement_pdf(org_id, entitlement_id)

get entitlement agreement PDF

Returns a presigned S3 URL for the agreement PDF of the given AWS entitlement. The URL is valid for 24 hours. Returns 404 if no agreement PDF has been synced yet.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # get entitlement agreement PDF
        api_response = api_instance.get_entitlement_pdf(org_id, entitlement_id)
        print("The response of EntitlementApi->get_entitlement_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->get_entitlement_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

**str**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Presigned URL |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entitlement_renewal_draft_offer**
> WorkloadOffer get_entitlement_renewal_draft_offer(org_id, entitlement_id)

Get the draft renewal offer for an entitlement

Return the pending draft renewal offer as a WorkloadOffer so the seller can resume editing it (AWS). 404 when there is no draft.

### Example


```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)


# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # Get the draft renewal offer for an entitlement
        api_response = api_instance.get_entitlement_renewal_draft_offer(org_id, entitlement_id)
        print("The response of EntitlementApi->get_entitlement_renewal_draft_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->get_entitlement_renewal_draft_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entitlement_term**
> WorkloadEntitlementTerm get_entitlement_term(org_id, entitlement_id, entitlement_term_id)

get entitlement term

Get the entitlement term by ID.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement_term import WorkloadEntitlementTerm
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    entitlement_term_id = 'entitlement_term_id_example' # str | Entitlement Term ID

    try:
        # get entitlement term
        api_response = api_instance.get_entitlement_term(org_id, entitlement_id, entitlement_term_id)
        print("The response of EntitlementApi->get_entitlement_term:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->get_entitlement_term: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **entitlement_term_id** | **str**| Entitlement Term ID | 

### Return type

[**WorkloadEntitlementTerm**](WorkloadEntitlementTerm.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_billing_refund_invoices**
> List[RefundableInvoice] list_billing_refund_invoices(org_id, entitlement_id, agreement_id=agreement_id)

list refundable invoices

List the invoices of an AWS entitlement that can still be refunded, for one billing term. Use it to pick the `invoiceId`, `agreementId` and amount for CreateBillingRefundRequests.

Each invoice carries `maxAdjustmentAmount`, the most that can still be refunded on it before tax; only invoices with an amount left are listed. An invoice with `kycRefundRestricted` true was issued by AWS EMEA SARL: AWS requires a KYC-verified user with MFA to refund it, so it cannot be refunded through this API and has to be adjusted in the AWS Marketplace console.

`agreementId` selects the billing term and must be one of this entitlement's terms; omit it for the current term. Billing adjustments are AWS only; any other entitlement returns 400. The entitlement's status does not matter: AWS decides per invoice which invoices can still be adjusted, including on a cancelled or expired agreement. A deleted entitlement returns 404.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.refundable_invoice import RefundableInvoice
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    agreement_id = 'agreement_id_example' # str | Billing term's marketplace agreement id; defaults to the current term (optional)

    try:
        # list refundable invoices
        api_response = api_instance.list_billing_refund_invoices(org_id, entitlement_id, agreement_id=agreement_id)
        print("The response of EntitlementApi->list_billing_refund_invoices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->list_billing_refund_invoices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **agreement_id** | **str**| Billing term&#39;s marketplace agreement id; defaults to the current term | [optional] 

### Return type

[**List[RefundableInvoice]**](RefundableInvoice.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Refundable invoices |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_billing_refund_requests**
> CrudListBaseResponseOrmBillingRefundRequest list_billing_refund_requests(org_id, entitlement_id, page_size=page_size, page_number=page_number, q=q, s=s)

list billing refund requests

List the refund requests of an entitlement, newest first, with filtering, sorting and pagination using the CRUD query language.

Use it to follow requests made with CreateBillingRefundRequests: `status` is DRAFT when created, PENDING_SUBMIT while it is being sent to AWS, SUBMIT_FAILED if AWS refused it, PENDING once AWS accepted it, then COMPLETED or FAILED when AWS has processed it.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_billing_refund_request import CrudListBaseResponseOrmBillingRefundRequest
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    page_size = 56 # int | Number of items per page (default 10, max 200) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., '(= status \\ (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (e.g., 'creation_time:desc,status:asc' or '-creation_time,status') (optional)

    try:
        # list billing refund requests
        api_response = api_instance.list_billing_refund_requests(org_id, entitlement_id, page_size=page_size, page_number=page_number, q=q, s=s)
        print("The response of EntitlementApi->list_billing_refund_requests:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->list_billing_refund_requests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **page_size** | **int**| Number of items per page (default 10, max 200) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., &#39;(&#x3D; status \\ | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format (e.g., &#39;creation_time:desc,status:asc&#39; or &#39;-creation_time,status&#39;) | [optional] 

### Return type

[**CrudListBaseResponseOrmBillingRefundRequest**](CrudListBaseResponseOrmBillingRefundRequest.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of billing refund requests |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_entitlement_cancellation_requests**
> CrudListBaseResponseOrmEntitlementCancellationRequest list_entitlement_cancellation_requests(org_id, entitlement_id, page_size=page_size, page_number=page_number, q=q, s=s)

list entitlement cancellation requests

List entitlement cancellation requests with filtering, sorting, and pagination.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_entitlement_cancellation_request import CrudListBaseResponseOrmEntitlementCancellationRequest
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    page_size = 56 # int | Number of items per page (default 10, max 200) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., '(= status \\ (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (e.g., 'created_at:desc,status:asc') (optional)

    try:
        # list entitlement cancellation requests
        api_response = api_instance.list_entitlement_cancellation_requests(org_id, entitlement_id, page_size=page_size, page_number=page_number, q=q, s=s)
        print("The response of EntitlementApi->list_entitlement_cancellation_requests:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->list_entitlement_cancellation_requests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **page_size** | **int**| Number of items per page (default 10, max 200) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., &#39;(&#x3D; status \\ | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format (e.g., &#39;created_at:desc,status:asc&#39;) | [optional] 

### Return type

[**CrudListBaseResponseOrmEntitlementCancellationRequest**](CrudListBaseResponseOrmEntitlementCancellationRequest.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of entitlement cancellation requests |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_entitlement_terms**
> List[WorkloadEntitlementTerm] list_entitlement_terms(org_id, entitlement_id)

list entitlement terms

List all Entitlement Terms of the given Entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement_term import WorkloadEntitlementTerm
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # list entitlement terms
        api_response = api_instance.list_entitlement_terms(org_id, entitlement_id)
        print("The response of EntitlementApi->list_entitlement_terms:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->list_entitlement_terms: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**List[WorkloadEntitlementTerm]**](WorkloadEntitlementTerm.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_entitlements**
> List[WorkloadEntitlement] list_entitlements(org_id, partner=partner, product_id=product_id, offer_id=offer_id, buyer_id=buyer_id, external_id=external_id, aws_account_id=aws_account_id, hubspot_deal_id=hubspot_deal_id, salesforce_opportunity_id=salesforce_opportunity_id, limit=limit, offset=offset, dynamics365_opportunity_id=dynamics365_opportunity_id)

list entitlements

List entitlements under the given organization with pagination and optional filters. NOTE: limit defaults to 1000 — always pass one. Use QueryEntitlements when you need to select fields, sort, or read fewer than a page: this endpoint returns whole records in no particular order.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    partner = 'partner_example' # str | filter by partner (optional)
    product_id = 'product_id_example' # str | filter by productId (optional)
    offer_id = 'offer_id_example' # str | filter by offerId (optional)
    buyer_id = 'buyer_id_example' # str | filter by buyerId (optional)
    external_id = 'external_id_example' # str | filter by externalId (optional)
    aws_account_id = 'aws_account_id_example' # str | filter by awsAccountId of the entitlement buyer (optional)
    hubspot_deal_id = 'hubspot_deal_id_example' # str | filter by hubspotDealId (optional)
    salesforce_opportunity_id = 'salesforce_opportunity_id_example' # str | filter by salesforceOpportunityId (optional)
    limit = 56 # int | List pagination size, default 1000, max value is 1000 (optional)
    offset = 56 # int | List pagination offset, default 0 (optional)
    dynamics365_opportunity_id = 'dynamics365_opportunity_id_example' # str | filter by Microsoft Dynamics 365 Opportunity ID (lowercased GUID, no braces) (optional)

    try:
        # list entitlements
        api_response = api_instance.list_entitlements(org_id, partner=partner, product_id=product_id, offer_id=offer_id, buyer_id=buyer_id, external_id=external_id, aws_account_id=aws_account_id, hubspot_deal_id=hubspot_deal_id, salesforce_opportunity_id=salesforce_opportunity_id, limit=limit, offset=offset, dynamics365_opportunity_id=dynamics365_opportunity_id)
        print("The response of EntitlementApi->list_entitlements:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->list_entitlements: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **partner** | **str**| filter by partner | [optional] 
 **product_id** | **str**| filter by productId | [optional] 
 **offer_id** | **str**| filter by offerId | [optional] 
 **buyer_id** | **str**| filter by buyerId | [optional] 
 **external_id** | **str**| filter by externalId | [optional] 
 **aws_account_id** | **str**| filter by awsAccountId of the entitlement buyer | [optional] 
 **hubspot_deal_id** | **str**| filter by hubspotDealId | [optional] 
 **salesforce_opportunity_id** | **str**| filter by salesforceOpportunityId | [optional] 
 **limit** | **int**| List pagination size, default 1000, max value is 1000 | [optional] 
 **offset** | **int**| List pagination offset, default 0 | [optional] 
 **dynamics365_opportunity_id** | **str**| filter by Microsoft Dynamics 365 Opportunity ID (lowercased GUID, no braces) | [optional] 

### Return type

[**List[WorkloadEntitlement]**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **opt_out_entitlement_renewal**
> WorkloadEntitlement opt_out_entitlement_renewal(org_id, entitlement_id)

Opt out of auto-renewal for an entitlement

Expire the pending renewal offer so the agreement does not auto-renew (AWS). Runs asynchronously; returns the entitlement.

### Example


```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)


# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # Opt out of auto-renewal for an entitlement
        api_response = api_instance.opt_out_entitlement_renewal(org_id, entitlement_id)
        print("The response of EntitlementApi->opt_out_entitlement_renewal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->opt_out_entitlement_renewal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **query_entitlements**
> CrudListBaseResponseOrmWorkloadEntitlement query_entitlements(org_id, page_size=page_size, page_number=page_number, q=q, s=s)

query entitlements

Query entitlements with filtering, sorting, and pagination using CRUD query language. Supports complex filters, sorting by multiple fields, and pagination.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_workload_entitlement import CrudListBaseResponseOrmWorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Number of items per page (default 10, max 1000) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., '(= status \\ (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (e.g., 'creation_time:desc,product_id:asc' or '-creation_time,product_id') (optional)

    try:
        # query entitlements
        api_response = api_instance.query_entitlements(org_id, page_size=page_size, page_number=page_number, q=q, s=s)
        print("The response of EntitlementApi->query_entitlements:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->query_entitlements: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Number of items per page (default 10, max 1000) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., &#39;(&#x3D; status \\ | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format (e.g., &#39;creation_time:desc,product_id:asc&#39; or &#39;-creation_time,product_id&#39;) | [optional] 

### Return type

[**CrudListBaseResponseOrmWorkloadEntitlement**](CrudListBaseResponseOrmWorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of entitlements |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **schedule_entitlement_cancellation**
> WorkloadEntitlement schedule_entitlement_cancellation(org_id, entitlement_id, data)

schedule entitlement cancellation

Schedule the cancellation of the given Entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.cancellation_schedule import CancellationSchedule
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.CancellationSchedule() # CancellationSchedule | RequestBody

    try:
        # schedule entitlement cancellation
        api_response = api_instance.schedule_entitlement_cancellation(org_id, entitlement_id, data)
        print("The response of EntitlementApi->schedule_entitlement_cancellation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->schedule_entitlement_cancellation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**CancellationSchedule**](CancellationSchedule.md)| RequestBody | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unschedule_entitlement_cancellation**
> WorkloadEntitlement unschedule_entitlement_cancellation(org_id, entitlement_id)

unschedule entitlement cancellation

Unschedule the cancellation of the given Entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID

    try:
        # unschedule entitlement cancellation
        api_response = api_instance.unschedule_entitlement_cancellation(org_id, entitlement_id)
        print("The response of EntitlementApi->unschedule_entitlement_cancellation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->unschedule_entitlement_cancellation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_entitlement_meta_info**
> WorkloadMetaInfo update_entitlement_meta_info(org_id, entitlement_id, data)

update entitlement meta info

Update the meta info of the given entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_meta_info import WorkloadMetaInfo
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.WorkloadMetaInfo() # WorkloadMetaInfo | Entitlement meta info to update

    try:
        # update entitlement meta info
        api_response = api_instance.update_entitlement_meta_info(org_id, entitlement_id, data)
        print("The response of EntitlementApi->update_entitlement_meta_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->update_entitlement_meta_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md)| Entitlement meta info to update | 

### Return type

[**WorkloadMetaInfo**](WorkloadMetaInfo.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_entitlement_name**
> WorkloadEntitlement update_entitlement_name(org_id, entitlement_id, data)

update entitlement name

Update the name of the given Entitlement.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.lib_update_entitlement_name_params import LibUpdateEntitlementNameParams
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.LibUpdateEntitlementNameParams() # LibUpdateEntitlementNameParams | UpdateEntitlementNameParams

    try:
        # update entitlement name
        api_response = api_instance.update_entitlement_name(org_id, entitlement_id, data)
        print("The response of EntitlementApi->update_entitlement_name:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->update_entitlement_name: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**LibUpdateEntitlementNameParams**](LibUpdateEntitlementNameParams.md)| UpdateEntitlementNameParams | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_entitlement_price_model**
> WorkloadEntitlement update_entitlement_price_model(org_id, entitlement_id, data)

update entitlement price model

Update the price model of the given entitlement, such as recurring commits, billable dimensions. Only applicable to non cloud billing partners.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.update_entitlement_price_model_params import UpdateEntitlementPriceModelParams
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.UpdateEntitlementPriceModelParams() # UpdateEntitlementPriceModelParams | Entitlement price model update params

    try:
        # update entitlement price model
        api_response = api_instance.update_entitlement_price_model(org_id, entitlement_id, data)
        print("The response of EntitlementApi->update_entitlement_price_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->update_entitlement_price_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**UpdateEntitlementPriceModelParams**](UpdateEntitlementPriceModelParams.md)| Entitlement price model update params | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_entitlement_seat**
> WorkloadEntitlement update_entitlement_seat(org_id, entitlement_id, new_seat)

update seat for the active AZURE subscription

Update the seat number for the active AZURE subscription.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_entitlement import WorkloadEntitlement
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    new_seat = 56 # int | New seat number

    try:
        # update seat for the active AZURE subscription
        api_response = api_instance.update_entitlement_seat(org_id, entitlement_id, new_seat)
        print("The response of EntitlementApi->update_entitlement_seat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->update_entitlement_seat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **new_seat** | **int**| New seat number | 

### Return type

[**WorkloadEntitlement**](WorkloadEntitlement.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | the original entitlement before the seat update |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **withdraw_entitlement_cancellation_request**
> OrmEntitlementCancellationRequest withdraw_entitlement_cancellation_request(org_id, entitlement_id, data)

withdraw entitlement cancellation request

Withdraw an entitlement cancellation request.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.entitlement_cancellation_request_withdraw import EntitlementCancellationRequestWithdraw
from suger_sdk_python.models.orm_entitlement_cancellation_request import OrmEntitlementCancellationRequest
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
    api_instance = suger_sdk_python.EntitlementApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    entitlement_id = 'entitlement_id_example' # str | Entitlement ID
    data = suger_sdk_python.EntitlementCancellationRequestWithdraw() # EntitlementCancellationRequestWithdraw | Withdraw request body

    try:
        # withdraw entitlement cancellation request
        api_response = api_instance.withdraw_entitlement_cancellation_request(org_id, entitlement_id, data)
        print("The response of EntitlementApi->withdraw_entitlement_cancellation_request:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntitlementApi->withdraw_entitlement_cancellation_request: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **entitlement_id** | **str**| Entitlement ID | 
 **data** | [**EntitlementCancellationRequestWithdraw**](EntitlementCancellationRequestWithdraw.md)| Withdraw request body | 

### Return type

[**OrmEntitlementCancellationRequest**](OrmEntitlementCancellationRequest.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

