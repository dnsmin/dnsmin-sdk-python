from dnsmin.transport import Transport, AsyncTransport
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.acl.policies import PoliciesAPI, AsyncPoliciesAPI
from dnsmin.resources.acl.principal_roles import PrincipalRolesAPI, AsyncPrincipalRolesAPI
from dnsmin.resources.acl.principals import PrincipalsAPI, AsyncPrincipalsAPI
from dnsmin.resources.acl.role_associations import RoleAssociationsAPI, AsyncRoleAssociationsAPI
from dnsmin.resources.acl.roles import RolesAPI, AsyncRolesAPI


class AclAPI(BaseAPI):
    """Provides a synchronous API client for managing authentication resources."""

    policies: PoliciesAPI
    """Provides a synchronous API client for managing policy resources."""

    principal_roles: PrincipalRolesAPI
    """Provides a synchronous API client for managing principal role resources."""

    principals: PrincipalsAPI
    """Provides a synchronous API client for managing principal resources."""

    role_associations: RoleAssociationsAPI
    """Provides a synchronous API client for managing role association resources."""

    roles: RolesAPI
    """Provides a synchronous API client for managing role resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.policies = PoliciesAPI(f"{self._path}/policies", transport)
        self.principal_roles = PrincipalRolesAPI(f"{self._path}/principal-roles", transport)
        self.principals = PrincipalsAPI(f"{self._path}/principals", transport)
        self.role_associations = RoleAssociationsAPI(f"{self._path}/role-associations", transport)
        self.roles = RolesAPI(f"{self._path}/roles", transport)


class AsyncAclAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing authentication resources."""

    policies: AsyncPoliciesAPI
    """Provides an asynchronous API client for managing policy resources."""

    principal_roles: AsyncPrincipalRolesAPI
    """Provides an asynchronous API client for managing principal role resources."""

    principals: AsyncPrincipalsAPI
    """Provides an asynchronous API client for managing principal resources."""

    role_associations: AsyncRoleAssociationsAPI
    """Provides an asynchronous API client for managing role association resources."""

    roles: AsyncRolesAPI
    """Provides an asynchronous API client for managing role resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.policies = AsyncPoliciesAPI(f"{self._path}/policies", transport)
        self.principal_roles = AsyncPrincipalRolesAPI(f"{self._path}/principal-roles", transport)
        self.principals = AsyncPrincipalsAPI(f"{self._path}/principals", transport)
        self.role_associations = AsyncRoleAssociationsAPI(f"{self._path}/role-associations", transport)
        self.roles = AsyncRolesAPI(f"{self._path}/roles", transport)
