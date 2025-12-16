class APIError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail
        super().__init__(f"{status_code}: {detail}")


class BadRequest(APIError):
    """
    This exception is raised when an API request contains a invalid input.
    """


class Unauthorized(APIError):
    """
    This exception is raised when an API request is made to a protected endpoint without authorization.
    """


class Forbidden(APIError):
    """
    This exception is raised when an API request is made to a protected endpoint without the appropriate permissions.
    """


class NotFound(APIError):
    """
    This exception is raised when an API request is made to a non-existent resource or endpoint.
    """


class ValidationError(APIError):
    """
    This exception is raised when an API request is made with input that did not pass validation.
    """


class ServerError(APIError):
    """
    This exception is raised when an API request results in an unexpected error on the server.
    """
