class BusinessLogicError(Exception):
    pass


class InvalidOperationError(BusinessLogicError):
    pass


class EntityNotFoundError(BusinessLogicError):
    pass


class ValidationError(BusinessLogicError):
    pass


class CapacityExceededError(BusinessLogicError):
    pass


class MembershipExpiredError(BusinessLogicError):
    pass


class InvalidLocationError(BusinessLogicError):
    pass


class ScheduleConflictError(BusinessLogicError):
    pass