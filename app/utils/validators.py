
import asyncio
import ipaddress
import socket
from urllib.parse import urlsplit


class URLValidationError(ValueError):
    """Raised when a URL is unsafe or invalid."""
    pass


async def validate_url(url: str) -> bool:
    """
    Validate URL and block private, local and non-public IP addresses.
    """

    # 1. Parse URL
    try:
        parsed = urlsplit(url)
    except ValueError:
        raise URLValidationError("Invalid URL format")

    # 2. Allow only HTTP and HTTPS
    if parsed.scheme not in ("http", "https"):
        raise URLValidationError("Only HTTP and HTTPS URLs are allowed")

    # 3. Check hostname
    hostname = parsed.hostname

    if not hostname:
        raise URLValidationError("URL must contain a valid hostname")

    hostname = hostname.rstrip(".").lower()

    # 4. Block local and internal hostnames
    blocked_hostnames = {
        "localhost",
        "localhost.localdomain",
        "metadata.google.internal",
    }

    if hostname in blocked_hostnames or hostname.endswith(".localhost"):
        raise URLValidationError("Localhost URLs are not allowed")

    if hostname.endswith(".local") or hostname.endswith(".internal"):
        raise URLValidationError("Internal hostnames are not allowed")

    # 5. Allow only standard web ports
    try:
        port = parsed.port
    except ValueError:
        raise URLValidationError("Invalid port number")

    if port is not None and port not in (80, 443):
        raise URLValidationError("Only ports 80 and 443 are allowed")

    # 6. Block embedded credentials
    if parsed.username or parsed.password:
        raise URLValidationError("URLs containing credentials are not allowed")

    # 7. Check direct IP addresses
    try:
        ip = ipaddress.ip_address(hostname)

        if not ip.is_global:
            raise URLValidationError(
                "Private or non-public IP addresses are not allowed"
            )

        return True

    except ValueError as error:
        if isinstance(error, URLValidationError):
            raise

    # 8. Resolve hostname and check all IP addresses
    try:
        loop = asyncio.get_running_loop()

        addresses = await loop.getaddrinfo(
            hostname,
            port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM,
        )

        if not addresses:
            raise URLValidationError("Unable to resolve website hostname")

        for address in addresses:
            ip_address = ipaddress.ip_address(address[4][0].split("%")[0])

            if not ip_address.is_global:
                raise URLValidationError(
                    "Website resolves to a private or non-public IP address"
                )

    except socket.gaierror:
        raise URLValidationError("Unable to resolve website hostname")

    except OSError:
        raise URLValidationError("Hostname validation failed")

    return True
