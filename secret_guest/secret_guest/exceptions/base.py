class SecretGuestError(Exception):
    pass


class NotFoundError(SecretGuestError):
    def __init__(self, message: str = "Object not found"):
        self.message = message
        super().__init__(message)


class AlreadyExistsError(SecretGuestError):
    def __init__(self, message: str = "Object already exists"):
        self.message = message
        super().__init__(message)


class ActionNotAllowedError(SecretGuestError):
    def __init__(self, message: str = "Not allowed"):
        self.message = message
        super().__init__(message)
