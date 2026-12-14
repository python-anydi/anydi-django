from typing import Annotated

from anydi import Inject
from django.http import HttpRequest, HttpResponse


def get_setting(
    request: HttpRequest,
    message: Annotated[str, "django.conf.settings.HELLO_MESSAGE"] = Inject(),
) -> HttpResponse:
    return HttpResponse(message)


async def get_setting_async(
    request: HttpRequest,
    message: Annotated[str, "django.conf.settings.HELLO_MESSAGE"] = Inject(),
) -> HttpResponse:
    return HttpResponse(message)


def get_configured_dependency(
    request: HttpRequest,
    message: Annotated[str, "configured-string"] = Inject(),
) -> HttpResponse:
    return HttpResponse(message)


def get_request_scoped_dependency(
    request: HttpRequest,
    request_id: Annotated[str, "request-id"] = Inject(),
) -> HttpResponse:
    return HttpResponse(request_id)


async def get_request_scoped_dependency_async(
    request: HttpRequest,
    request_id: Annotated[str, "request-id"] = Inject(),
) -> HttpResponse:
    return HttpResponse(request_id)
