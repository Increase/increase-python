# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = [
    "SecurityAuditLog",
    "Action",
    "ActionAuthorizedOAuthApplication",
    "ActionChangedPassword",
    "ActionChangedRole",
    "ActionCreatedGroup",
    "ActionCreatedGroupInvitation",
    "ActionCreatedOAuthConnection",
    "ActionCreatedProductionAPIKey",
    "ActionDeactivatedOAuthConnection",
    "ActionDeletedProductionAPIKey",
    "ActionDisabledAPITransferApprovals",
    "ActionDisabledDashboardTransferApprovals",
    "ActionDisabledMultifactor",
    "ActionEnabledAPITransferApprovals",
    "ActionEnabledDashboardTransferApprovals",
    "ActionEnabledMultifactor",
    "ActionJoinedGroup",
    "ActionLeftGroup",
    "ActionRemovedUser",
    "ActionTransferredGroupOwnership",
    "ActionUpdatedProductionAPIKeyAllowedIPAddresses",
    "Actor",
    "ActorUser",
]


class ActionAuthorizedOAuthApplication(BaseModel):
    """
    Extra details about an `authorized_oauth_application` event, present if and only if the category is `authorized_oauth_application`.
    """

    pass


class ActionChangedPassword(BaseModel):
    """
    Extra details about a `changed_password` event, present if and only if the category is `changed_password`.
    """

    pass


class ActionChangedRole(BaseModel):
    """
    Extra details about a `changed_role` event, present if and only if the category is `changed_role`.
    """

    team_member_email: str
    """The email address of the user with an updated role."""


class ActionCreatedGroup(BaseModel):
    """
    Extra details about a `created_group` event, present if and only if the category is `created_group`.
    """

    pass


class ActionCreatedGroupInvitation(BaseModel):
    """
    Extra details about a `created_group_invitation` event, present if and only if the category is `created_group_invitation`.
    """

    team_member_email: str
    """The email address of the user invited to the group."""


class ActionCreatedOAuthConnection(BaseModel):
    """
    Extra details about a `created_oauth_connection` event, present if and only if the category is `created_oauth_connection`.
    """

    pass


class ActionCreatedProductionAPIKey(BaseModel):
    """
    Extra details about a `created_production_api_key` event, present if and only if the category is `created_production_api_key`.
    """

    pass


class ActionDeactivatedOAuthConnection(BaseModel):
    """
    Extra details about a `deactivated_oauth_connection` event, present if and only if the category is `deactivated_oauth_connection`.
    """

    pass


class ActionDeletedProductionAPIKey(BaseModel):
    """
    Extra details about a `deleted_production_api_key` event, present if and only if the category is `deleted_production_api_key`.
    """

    pass


class ActionDisabledAPITransferApprovals(BaseModel):
    """
    Extra details about a `disabled_api_transfer_approvals` event, present if and only if the category is `disabled_api_transfer_approvals`.
    """

    program_id: str
    """The identifier of the Program with updated settings."""


class ActionDisabledDashboardTransferApprovals(BaseModel):
    """
    Extra details about a `disabled_dashboard_transfer_approvals` event, present if and only if the category is `disabled_dashboard_transfer_approvals`.
    """

    program_id: str
    """The identifier of the Program with updated settings."""


class ActionDisabledMultifactor(BaseModel):
    """
    Extra details about a `disabled_multifactor` event, present if and only if the category is `disabled_multifactor`.
    """

    pass


class ActionEnabledAPITransferApprovals(BaseModel):
    """
    Extra details about an `enabled_api_transfer_approvals` event, present if and only if the category is `enabled_api_transfer_approvals`.
    """

    program_id: str
    """The identifier of the Program with updated settings."""


class ActionEnabledDashboardTransferApprovals(BaseModel):
    """
    Extra details about an `enabled_dashboard_transfer_approvals` event, present if and only if the category is `enabled_dashboard_transfer_approvals`.
    """

    program_id: str
    """The identifier of the Program with updated settings."""


class ActionEnabledMultifactor(BaseModel):
    """
    Extra details about an `enabled_multifactor` event, present if and only if the category is `enabled_multifactor`.
    """

    pass


class ActionJoinedGroup(BaseModel):
    """
    Extra details about a `joined_group` event, present if and only if the category is `joined_group`.
    """

    pass


class ActionLeftGroup(BaseModel):
    """
    Extra details about a `left_group` event, present if and only if the category is `left_group`.
    """

    pass


class ActionRemovedUser(BaseModel):
    """
    Extra details about a `removed_user` event, present if and only if the category is `removed_user`.
    """

    team_member_email: str
    """The email address of the user removed from the group."""


class ActionTransferredGroupOwnership(BaseModel):
    """
    Extra details about a `transferred_group_ownership` event, present if and only if the category is `transferred_group_ownership`.
    """

    team_member_email: str
    """The email address of the new owner."""


class ActionUpdatedProductionAPIKeyAllowedIPAddresses(BaseModel):
    """
    Extra details about an `updated_production_api_key_allowed_ip_addresses` event, present if and only if the category is `updated_production_api_key_allowed_ip_addresses`.
    """

    pass


class Action(BaseModel):
    """Details about the activity. The type of activity is identified by `category`."""

    authorized_oauth_application: Optional[ActionAuthorizedOAuthApplication] = None
    """
    Extra details about an `authorized_oauth_application` event, present if and only
    if the category is `authorized_oauth_application`.
    """

    category: Literal[
        "changed_password",
        "created_group",
        "left_group",
        "joined_group",
        "enabled_multifactor",
        "disabled_multifactor",
        "created_group_invitation",
        "created_production_api_key",
        "deleted_production_api_key",
        "updated_production_api_key_allowed_ip_addresses",
        "transferred_group_ownership",
        "enabled_api_transfer_approvals",
        "disabled_api_transfer_approvals",
        "enabled_dashboard_transfer_approvals",
        "disabled_dashboard_transfer_approvals",
        "changed_role",
        "removed_user",
        "created_oauth_connection",
        "deactivated_oauth_connection",
        "authorized_oauth_application",
    ]
    """The type of activity.

    - `changed_password` - The user updated their password.
    - `created_group` - The user created this group.
    - `left_group` - The user left this group.
    - `joined_group` - The user was added to this group.
    - `enabled_multifactor` - The user activated a second factor device for login.
    - `disabled_multifactor` - The user deactivated a second factor device for
      login.
    - `created_group_invitation` - The user invited a new member to the team.
    - `created_production_api_key` - The user created a production API key.
    - `deleted_production_api_key` - The user deleted a production API key.
    - `updated_production_api_key_allowed_ip_addresses` - The user updated a
      production API key's allowlist of IP addresses.
    - `transferred_group_ownership` - The user transferred ownership of the group to
      a different team member.
    - `enabled_api_transfer_approvals` - The user updated the group setting that
      requires transfer approvals for transfers initiated via API.
    - `disabled_api_transfer_approvals` - The user updated the group setting that
      removes the required transfer approvals for transfers initiated via API.
    - `enabled_dashboard_transfer_approvals` - The user updated the group setting
      that requires transfer approvals for transfers initiated via dashboard.
    - `disabled_dashboard_transfer_approvals` - The user updated the group setting
      that removes the required transfer approvals for transfers initiated via
      dashboard.
    - `changed_role` - The user changed the role assigned to another team member.
    - `removed_user` - The user removed a different team member.
    - `created_oauth_connection` - The user completed the final step in linking an
      OAuth Application to this group.
    - `deactivated_oauth_connection` - The user removed an OAuth Application link
      from this group.
    - `authorized_oauth_application` - The user initiated the first step in linking
      an OAuth Application to this group.
    """

    changed_password: Optional[ActionChangedPassword] = None
    """
    Extra details about a `changed_password` event, present if and only if the
    category is `changed_password`.
    """

    changed_role: Optional[ActionChangedRole] = None
    """
    Extra details about a `changed_role` event, present if and only if the category
    is `changed_role`.
    """

    created_group: Optional[ActionCreatedGroup] = None
    """
    Extra details about a `created_group` event, present if and only if the category
    is `created_group`.
    """

    created_group_invitation: Optional[ActionCreatedGroupInvitation] = None
    """
    Extra details about a `created_group_invitation` event, present if and only if
    the category is `created_group_invitation`.
    """

    created_oauth_connection: Optional[ActionCreatedOAuthConnection] = None
    """
    Extra details about a `created_oauth_connection` event, present if and only if
    the category is `created_oauth_connection`.
    """

    created_production_api_key: Optional[ActionCreatedProductionAPIKey] = None
    """
    Extra details about a `created_production_api_key` event, present if and only if
    the category is `created_production_api_key`.
    """

    deactivated_oauth_connection: Optional[ActionDeactivatedOAuthConnection] = None
    """
    Extra details about a `deactivated_oauth_connection` event, present if and only
    if the category is `deactivated_oauth_connection`.
    """

    deleted_production_api_key: Optional[ActionDeletedProductionAPIKey] = None
    """
    Extra details about a `deleted_production_api_key` event, present if and only if
    the category is `deleted_production_api_key`.
    """

    disabled_api_transfer_approvals: Optional[ActionDisabledAPITransferApprovals] = None
    """
    Extra details about a `disabled_api_transfer_approvals` event, present if and
    only if the category is `disabled_api_transfer_approvals`.
    """

    disabled_dashboard_transfer_approvals: Optional[ActionDisabledDashboardTransferApprovals] = None
    """
    Extra details about a `disabled_dashboard_transfer_approvals` event, present if
    and only if the category is `disabled_dashboard_transfer_approvals`.
    """

    disabled_multifactor: Optional[ActionDisabledMultifactor] = None
    """
    Extra details about a `disabled_multifactor` event, present if and only if the
    category is `disabled_multifactor`.
    """

    enabled_api_transfer_approvals: Optional[ActionEnabledAPITransferApprovals] = None
    """
    Extra details about an `enabled_api_transfer_approvals` event, present if and
    only if the category is `enabled_api_transfer_approvals`.
    """

    enabled_dashboard_transfer_approvals: Optional[ActionEnabledDashboardTransferApprovals] = None
    """
    Extra details about an `enabled_dashboard_transfer_approvals` event, present if
    and only if the category is `enabled_dashboard_transfer_approvals`.
    """

    enabled_multifactor: Optional[ActionEnabledMultifactor] = None
    """
    Extra details about an `enabled_multifactor` event, present if and only if the
    category is `enabled_multifactor`.
    """

    joined_group: Optional[ActionJoinedGroup] = None
    """
    Extra details about a `joined_group` event, present if and only if the category
    is `joined_group`.
    """

    left_group: Optional[ActionLeftGroup] = None
    """
    Extra details about a `left_group` event, present if and only if the category is
    `left_group`.
    """

    removed_user: Optional[ActionRemovedUser] = None
    """
    Extra details about a `removed_user` event, present if and only if the category
    is `removed_user`.
    """

    transferred_group_ownership: Optional[ActionTransferredGroupOwnership] = None
    """
    Extra details about a `transferred_group_ownership` event, present if and only
    if the category is `transferred_group_ownership`.
    """

    updated_production_api_key_allowed_ip_addresses: Optional[ActionUpdatedProductionAPIKeyAllowedIPAddresses] = None
    """
    Extra details about an `updated_production_api_key_allowed_ip_addresses` event,
    present if and only if the category is
    `updated_production_api_key_allowed_ip_addresses`.
    """


class ActorUser(BaseModel):
    """Details about the user actor, present if and only if the category is `user`."""

    email: str
    """The email address of the user."""


class Actor(BaseModel):
    """The user or process performing the action."""

    category: Literal["user"]
    """The only presently supported value is `user`.

    Your code should handle potential future types of actors.

    - `user` - A user in the dashboard.
    """

    user: Optional[ActorUser] = None
    """Details about the user actor, present if and only if the category is `user`."""


class SecurityAuditLog(BaseModel):
    """
    Security Audit Logs are generated by Increase when a user in your Group takes an important action, like inviting a new team member or revoking an API key. A best practice is to poll this API for new activity and add events to your Security Information and Event Management (SIEM) database. Each log contains information about the type of activity at the key `action.category` and who caused it under the key `actor.user.email`.
    """

    id: str
    """The Security Audit Log identifier."""

    action: Action
    """Details about the activity. The type of activity is identified by `category`."""

    actor: Actor
    """The user or process performing the action."""

    created_at: datetime
    """
    The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time at which
    the Security Audit Log was created.
    """

    ip_address: Optional[str] = None
    """The IP address the actor used to access Increase."""

    type: Literal["security_audit_log"]
    """A constant representing the object's type.

    For this resource it will always be `security_audit_log`.
    """

    user_agent: Optional[str] = None
    """The HTTP User-Agent the actor used to access Increase."""
