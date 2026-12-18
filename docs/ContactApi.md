# suger_sdk_python.ContactApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_contact_to_buyer**](ContactApi.md#add_contact_to_buyer) | **POST** /org/{orgId}/contact/{contactId}/buyer/{buyerId} | add contact to buyer
[**add_contact_to_offer**](ContactApi.md#add_contact_to_offer) | **POST** /org/{orgId}/contact/{contactId}/offer/{offerId} | add contact to offer
[**batch_create_contacts**](ContactApi.md#batch_create_contacts) | **POST** /org/{orgId}/contact/batch | batch create contacts
[**create_contact**](ContactApi.md#create_contact) | **POST** /org/{orgId}/contact | create contact
[**get_contact**](ContactApi.md#get_contact) | **GET** /org/{orgId}/contact/{contactId} | get contact
[**list_contacts**](ContactApi.md#list_contacts) | **GET** /org/{orgId}/contact | list contacts
[**query_contacts**](ContactApi.md#query_contacts) | **GET** /org/{orgId}/contact/query | query contacts
[**remove_contact_from_buyer**](ContactApi.md#remove_contact_from_buyer) | **DELETE** /org/{orgId}/contact/{contactId}/buyer/{buyerId} | remove contact from buyer
[**remove_contact_from_offer**](ContactApi.md#remove_contact_from_offer) | **DELETE** /org/{orgId}/contact/{contactId}/offer/{offerId} | remove contact from offer
[**update_contact**](ContactApi.md#update_contact) | **PATCH** /org/{orgId}/contact/{contactId} | update contact
[**update_contact_tags**](ContactApi.md#update_contact_tags) | **PATCH** /org/{orgId}/contact/{contactId}/tag | update contact tags


# **add_contact_to_buyer**
> IdentityBuyer add_contact_to_buyer(org_id, buyer_id, contact_id)

add contact to buyer

add contact to buyer by the given organization, buyer id and contact id.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_buyer import IdentityBuyer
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    buyer_id = 'buyer_id_example' # str | Buyer ID
    contact_id = 'contact_id_example' # str | Contact ID

    try:
        # add contact to buyer
        api_response = api_instance.add_contact_to_buyer(org_id, buyer_id, contact_id)
        print("The response of ContactApi->add_contact_to_buyer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->add_contact_to_buyer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **buyer_id** | **str**| Buyer ID | 
 **contact_id** | **str**| Contact ID | 

### Return type

[**IdentityBuyer**](IdentityBuyer.md)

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

# **add_contact_to_offer**
> str add_contact_to_offer(org_id, contact_id, offer_id)

add contact to offer

Add the contact to the offer's contacts. Both the offer and the contact must exist in the organization. Adding a contact that is already on the offer changes nothing.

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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_id = 'contact_id_example' # str | Contact ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # add contact to offer
        api_response = api_instance.add_contact_to_offer(org_id, contact_id, offer_id)
        print("The response of ContactApi->add_contact_to_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->add_contact_to_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_id** | **str**| Contact ID | 
 **offer_id** | **str**| Offer ID | 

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
**200** | The updated offer as JSON, or null when the contact was already on the offer |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **batch_create_contacts**
> List[List[IdentityContact]] batch_create_contacts(org_id, data)

batch create contacts

Create up to 100 contacts under the given organization. Every contact needs an emailAddress; more than 100 contacts, or a contact without an emailAddress, returns 400. If an email address already exists, return the existing contact. Contacts are created one at a time in order, so a contact without an emailAddress or an error partway through leaves the contacts before it created.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_contact import IdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = [suger_sdk_python.IdentityContact()] # List[IdentityContact] | RequestBody

    try:
        # batch create contacts
        api_response = api_instance.batch_create_contacts(org_id, data)
        print("The response of ContactApi->batch_create_contacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->batch_create_contacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**List[IdentityContact]**](IdentityContact.md)| RequestBody | 

### Return type

**List[List[IdentityContact]]**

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

# **create_contact**
> IdentityContact create_contact(org_id, data)

create contact

Create a contact under the given organization. emailAddress is required (400 without it) and is stored in lower case. If the email address already exists, return the existing contact.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_contact import IdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.IdentityContact() # IdentityContact | RequestBody

    try:
        # create contact
        api_response = api_instance.create_contact(org_id, data)
        print("The response of ContactApi->create_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->create_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**IdentityContact**](IdentityContact.md)| RequestBody | 

### Return type

[**IdentityContact**](IdentityContact.md)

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

# **get_contact**
> IdentityContact get_contact(org_id, contact_id)

get contact

Get the Contact by the given contact ID.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_contact import IdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_id = 'contact_id_example' # str | Contact ID

    try:
        # get contact
        api_response = api_instance.get_contact(org_id, contact_id)
        print("The response of ContactApi->get_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->get_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_id** | **str**| Contact ID | 

### Return type

[**IdentityContact**](IdentityContact.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The contact |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_contacts**
> List[IdentityContact] list_contacts(org_id, contact_ids=contact_ids, email_domain=email_domain, keyword=keyword, limit=limit, offset=offset)

list contacts

List all contacts under the given organization. If contactIds parameter is provided, return only those specific contacts. Results come back in no particular order and this operation takes no sort parameter, so it cannot answer "top N by ..." questions; QueryContacts covers ordering, numeric comparisons, and the co-sell metric fields such as open pipeline.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_contact import IdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_ids = 'contact_ids_example' # str | Comma-separated list of contact IDs to fetch specific contacts, up to 100 IDs (optional)
    email_domain = 'email_domain_example' # str | Email domain to filter contacts (optional)
    keyword = 'keyword_example' # str | Keyword to search contacts by name or email, at most 100 bytes (optional)
    limit = 56 # int | List pagination size, default 1000, max value is 1000 (ignored when contactIds is provided) (optional)
    offset = 56 # int | List pagination offset, default 0 (ignored when contactIds is provided) (optional)

    try:
        # list contacts
        api_response = api_instance.list_contacts(org_id, contact_ids=contact_ids, email_domain=email_domain, keyword=keyword, limit=limit, offset=offset)
        print("The response of ContactApi->list_contacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->list_contacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_ids** | **str**| Comma-separated list of contact IDs to fetch specific contacts, up to 100 IDs | [optional] 
 **email_domain** | **str**| Email domain to filter contacts | [optional] 
 **keyword** | **str**| Keyword to search contacts by name or email, at most 100 bytes | [optional] 
 **limit** | **int**| List pagination size, default 1000, max value is 1000 (ignored when contactIds is provided) | [optional] 
 **offset** | **int**| List pagination offset, default 0 (ignored when contactIds is provided) | [optional] 

### Return type

[**List[IdentityContact]**](IdentityContact.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error: more than 100 contactIds, a limit outside 1-1000, a negative offset, or a keyword longer than 100 bytes |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **query_contacts**
> CrudListBaseResponseOrmIdentityContact query_contacts(org_id, page_size=page_size, page_number=page_number, qs=qs, q=q, ss=ss, s=s)

query contacts

Query contacts with filtering, sorting, and pagination using the CRUD query language. Use it to rank or narrow contacts by a stored value, such as the top 10 AWS sales reps by open pipeline. Filtering and sorting are applied across the whole result set before pagination, so page 1 holds the global top N. Filters go in q, with qs=json selecting a tree of {"operator","field","value"} nodes combined by and/or; operators include =, !=, >, >=, <, <=, between, in, like, ilike, contains, exists and is_null. Sorts go in s, with ss=json selecting [{"field":"...","direction":"DESC","type":"numeric","nullsLast":true}]. Set type=numeric when ordering by a number, so 1000000 orders above 72000, and nullsLast=true so contacts with no value for that field collect at the end in both directions. Set type=numeric only on a field that holds numbers: a numeric sort over text values is rejected with an invalid-input-syntax error, so order text fields with the default type=text. Cloud partner reps carry co-sell metrics under info.cosellPartnerMetrics: accountCount, inboundReferralCount, outboundReferralCount, closedWonCount, closedLostCount, successRate (win rate from 0 to 100), lastActiveTime, managedDomains, industries, plus pipeline and closedWonAmount. Those last two are objects keyed by currency, so address one currency per query, as in info.cosellPartnerMetrics.pipeline.USD; a contact whose pipeline is held in another currency will not match. A cloud partner rep is identified by the tags array, which carries "partner" together with one of "aws", "azure" or "gcp". The console's Cloud Contacts view narrows further to reps holding a cloud-provider email address, so include that clause to reproduce the same set of rows it shows. Worked example for the top 10 AWS reps by open pipeline: qs=json, q={"operator":"and","args":[{"operator":"contains","field":"tags","value":"partner"},{"operator":"contains","field":"tags","value":"aws"},{"operator":"ilike","field":"email_address","value":"@amazon."}]}, ss=json, s=[{"field":"info.cosellPartnerMetrics.pipeline.USD","direction":"DESC","type":"numeric","nullsLast":true}], page_size=10. ListContacts looks contacts up by keyword, email domain, or explicit IDs and returns them without ordering; ordering and the metric fields described above are available on this operation.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_identity_contact import CrudListBaseResponseOrmIdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Number of items per page (default 10, max 1000) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    qs = 'qs_example' # str | Query style: 'json' or 'lisp' (default 'lisp') (optional)
    q = 'q_example' # str | Filter expression in the format specified by qs param. Numeric comparisons (>, >=, <, <=, between) on a numeric field are compared as numbers whether the value is sent as a JSON number or as a string. (optional)
    ss = 'ss_example' # str | Sort style: 'json' or 'simple' (default 'simple'). Use 'json' to set type=numeric and nullsLast, which the 'simple' style cannot express. (optional)
    s = 's_example' # str | Sort expression in the format specified by ss param. With ss=json this is a list of objects carrying field, direction (ASC or DESC), type (numeric, timestamp or text) and nullsLast; see this operation's description for a worked example. (optional)

    try:
        # query contacts
        api_response = api_instance.query_contacts(org_id, page_size=page_size, page_number=page_number, qs=qs, q=q, ss=ss, s=s)
        print("The response of ContactApi->query_contacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->query_contacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Number of items per page (default 10, max 1000) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **qs** | **str**| Query style: &#39;json&#39; or &#39;lisp&#39; (default &#39;lisp&#39;) | [optional] 
 **q** | **str**| Filter expression in the format specified by qs param. Numeric comparisons (&gt;, &gt;&#x3D;, &lt;, &lt;&#x3D;, between) on a numeric field are compared as numbers whether the value is sent as a JSON number or as a string. | [optional] 
 **ss** | **str**| Sort style: &#39;json&#39; or &#39;simple&#39; (default &#39;simple&#39;). Use &#39;json&#39; to set type&#x3D;numeric and nullsLast, which the &#39;simple&#39; style cannot express. | [optional] 
 **s** | **str**| Sort expression in the format specified by ss param. With ss&#x3D;json this is a list of objects carrying field, direction (ASC or DESC), type (numeric, timestamp or text) and nullsLast; see this operation&#39;s description for a worked example. | [optional] 

### Return type

[**CrudListBaseResponseOrmIdentityContact**](CrudListBaseResponseOrmIdentityContact.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of contacts |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **remove_contact_from_buyer**
> str remove_contact_from_buyer(org_id, buyer_id, contact_id)

remove contact from buyer

remove contact from buyer by the given organization, buyer id and contact id.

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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    buyer_id = 'buyer_id_example' # str | Buyer ID
    contact_id = 'contact_id_example' # str | Contact ID

    try:
        # remove contact from buyer
        api_response = api_instance.remove_contact_from_buyer(org_id, buyer_id, contact_id)
        print("The response of ContactApi->remove_contact_from_buyer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->remove_contact_from_buyer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **buyer_id** | **str**| Buyer ID | 
 **contact_id** | **str**| Contact ID | 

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
**200** | empty string if success |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **remove_contact_from_offer**
> str remove_contact_from_offer(org_id, contact_id, offer_id)

remove contact from offer

remove contact from offer by given organization, offer id and contact id.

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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_id = 'contact_id_example' # str | Contact ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # remove contact from offer
        api_response = api_instance.remove_contact_from_offer(org_id, contact_id, offer_id)
        print("The response of ContactApi->remove_contact_from_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->remove_contact_from_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_id** | **str**| Contact ID | 
 **offer_id** | **str**| Offer ID | 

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
**200** | empty string if success |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_contact**
> IdentityContact update_contact(org_id, contact_id, data)

update contact

Update the contact for the given organization and contact ID. This endpoint supports partial updates. Only the fields provided in the request body will be updated. To clear a field, provide it with an empty value.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.identity_contact import IdentityContact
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_id = 'contact_id_example' # str | Contact ID
    data = suger_sdk_python.IdentityContact() # IdentityContact | Request Body

    try:
        # update contact
        api_response = api_instance.update_contact(org_id, contact_id, data)
        print("The response of ContactApi->update_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->update_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_id** | **str**| Contact ID | 
 **data** | [**IdentityContact**](IdentityContact.md)| Request Body | 

### Return type

[**IdentityContact**](IdentityContact.md)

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

# **update_contact_tags**
> List[str] update_contact_tags(org_id, contact_id, data)

update contact tags

Update the tags for a contact. Tags must be alphabetic strings, max 10 characters each, max 5 tags total.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.update_contact_tags_request import UpdateContactTagsRequest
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
    api_instance = suger_sdk_python.ContactApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    contact_id = 'contact_id_example' # str | Contact ID
    data = suger_sdk_python.UpdateContactTagsRequest() # UpdateContactTagsRequest | Request Body

    try:
        # update contact tags
        api_response = api_instance.update_contact_tags(org_id, contact_id, data)
        print("The response of ContactApi->update_contact_tags:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactApi->update_contact_tags: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **contact_id** | **str**| Contact ID | 
 **data** | [**UpdateContactTagsRequest**](UpdateContactTagsRequest.md)| Request Body | 

### Return type

**List[str]**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully validated and updated tags |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

