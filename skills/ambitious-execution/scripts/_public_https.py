"""Bounded, read-only transport for the skill's public lookups."""

from concurrent.futures import Future, TimeoutError as FutureTimeoutError
from http.client import HTTPException
import re
from threading import Thread
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


MAX_ASSET_BYTES = 256 * 1024
ASSET_TIMEOUT = 8  # Seconds per public asset, including headers and body.


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch_text(url):
    """Read one fixed public HTTPS URL without following redirects."""
    if not url.startswith("https://"):
        raise ValueError("expected a public HTTPS URL")
    result = Future()

    def read():
        try:
            opener = build_opener(NoRedirect())
            request = Request(url, headers={"User-Agent": "AgentCore-AmbitiousExecution/1.0"})
            with opener.open(request, timeout=ASSET_TIMEOUT) as response:
                if response.status != 200:
                    raise ValueError(f"unexpected HTTP {response.status}")
                length = response.headers.get("Content-Length")
                if length is not None:
                    if not re.fullmatch(r"[0-9]+", length):
                        raise ValueError("invalid Content-Length")
                    if len(length) > 16 or int(length) > MAX_ASSET_BYTES:
                        raise ValueError("response exceeds size limit")
                body = response.read(MAX_ASSET_BYTES + 1)
                if len(body) > MAX_ASSET_BYTES:
                    raise ValueError("response exceeds size limit")
                if length is not None and len(body) != int(length):
                    raise ValueError("incomplete response")
                result.set_result(body.decode("utf-8-sig"))
        except Exception as error:
            result.set_exception(error)

    # A socket timeout alone does not bound DNS or a slow drip of response bytes.
    Thread(target=read, daemon=True).start()
    try:
        return result.result(timeout=ASSET_TIMEOUT)
    except (FutureTimeoutError, TimeoutError) as error:
        raise ValueError("request timed out") from error
    except HTTPError as error:
        error.close()
        raise ValueError(f"HTTP {error.code}") from error
    except (OSError, HTTPException, UnicodeError) as error:
        raise ValueError(f"could not read public asset ({type(error).__name__})") from error
