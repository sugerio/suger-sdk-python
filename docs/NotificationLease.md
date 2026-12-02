# NotificationLease

Notification delivery lease (claim → send → mark sent).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**claimed_at** | **datetime** |  | [optional] 
**sent_at** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.notification_lease import NotificationLease

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationLease from a JSON string
notification_lease_instance = NotificationLease.from_json(json)
# print the JSON string representation of the object
print(NotificationLease.to_json())

# convert the object into a dict
notification_lease_dict = notification_lease_instance.to_dict()
# create an instance of NotificationLease from a dict
notification_lease_from_dict = NotificationLease.from_dict(notification_lease_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


