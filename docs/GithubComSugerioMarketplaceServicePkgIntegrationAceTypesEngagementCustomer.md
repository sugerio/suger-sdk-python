# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_name** | **str** | Represents the name of the customer’s company associated with the Engagement Invitation. This field is used to identify the customer. Type: String Length Constraints: Minimum length of 1. Maximum length of 80. Pattern: ^[\\p{L}\\p{N}\\p{P}\\p{Z}]+$ Required: Yes | [optional] 
**country_code** | **str** | Indicates the country in which the customer’s company operates. This field is useful for understanding regional requirements or compliance needs. Type: String Valid Values: US | AF | AX | AL | DZ | AS | AD | AO | AI | AQ | AG | AR | AM | AW | AU | AT | AZ | BS | BH | BD | BB | BY | BE | BZ | BJ | BM | BT | BO | BQ | BA | BW | BV | BR | IO | BN | BG | BF | BI | KH | CM | CA | CV | KY | CF | TD | CL | CN | CX | CC | CO | KM | CG | CK | CR | CI | HR | CU | CW | CY | CZ | CD | DK | DJ | DM | DO | EC | EG | SV | GQ | ER | EE | ET | FK | FO | FJ | FI | FR | GF | PF | TF | GA | GM | GE | DE | GH | GI | GR | GL | GD | GP | GU | GT | GG | GN | GW | GY | HT | HM | VA | HN | HK | HU | IS | IN | ID | IR | IQ | IE | IM | IL | IT | JM | JP | JE | JO | KZ | KE | KI | KR | KW | KG | LA | LV | LB | LS | LR | LY | LI | LT | LU | MO | MK | MG | MW | MY | MV | ML | MT | MH | MQ | MR | MU | YT | MX | FM | MD | MC | MN | ME | MS | MA | MZ | MM | NA | NR | NP | NL | AN | NC | NZ | NI | NE | NG | NU | NF | MP | NO | OM | PK | PW | PS | PA | PG | PY | PE | PH | PN | PL | PT | PR | QA | RE | RO | RU | RW | BL | SH | KN | LC | MF | PM | VC | WS | SM | ST | SA | SN | RS | SC | SL | SG | SX | SK | SI | SB | SO | ZA | GS | SS | ES | LK | SD | SR | SJ | SZ | SE | CH | SY | TW | TJ | TZ | TH | TL | TG | TK | TO | TT | TN | TR | TM | TC | TV | UG | UA | AE | GB | UM | UY | UZ | VU | VE | VN | VG | VI | WF | EH | YE | ZM | ZW Required: Yes | [optional] 
**industry** | **str** | Specifies the industry to which the customer’s company belongs. This field helps categorize the opportunity based on the customer’s business sector. Type: String Valid Values: Aerospace | Agriculture | Automotive | Computers and Electronics | Consumer Goods | Education | Energy - Oil and Gas | Energy - Power and Utilities | Financial Services | Gaming | Government | Healthcare | Hospitality | Life Sciences | Manufacturing | Marketing and Advertising | Media and Entertainment | Mining | Non-Profit Organization | Professional Services | Real Estate and Construction | Retail | Software and Internet | Telecommunications | Transportation and Logistics | Travel | Wholesale and Distribution | Other Required: Yes | [optional] 
**website_url** | **str** | Provides the website URL of the customer’s company. This field helps partners verify the legitimacy and size of the customer organization. Type: String Length Constraints: Minimum length of 4. Maximum length of 255. Pattern: ^((http|https)://)??(www[.])??([a-zA-Z0-9]|-)+?([.][a-zA-Z0-9(-|/|&#x3D;|?)??]+?)+?$ Required: Yes | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_engagement_customer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


