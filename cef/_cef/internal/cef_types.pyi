# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import enum
from typing import Final, overload

from ..internal.cef_time_wrappers import CefBaseTime
from ..internal.cef_types_wrappers import CefInsets, CefPoint, CefRect, CefSize

class cef_log_severity_t(enum.IntEnum):
    """
    Log severity levels.
    """

    LOGSEVERITY_DEFAULT = 0
    """
    Default logging (currently INFO logging).
    """

    LOGSEVERITY_VERBOSE = 1
    """
    Verbose logging.
    """

    LOGSEVERITY_DEBUG = 1
    """
    DEBUG logging.
    """

    LOGSEVERITY_INFO = 2
    """
    INFO logging.
    """

    LOGSEVERITY_WARNING = 3
    """
    WARNING logging.
    """

    LOGSEVERITY_ERROR = 4
    """
    ERROR logging.
    """

    LOGSEVERITY_FATAL = 5
    """
    FATAL logging.
    """

    LOGSEVERITY_DISABLE = 99
    """
    Disable logging to file for all messages, and to stderr for messages with
    severity less than FATAL.
    """

LOGSEVERITY_DEFAULT: Final = cef_log_severity_t.LOGSEVERITY_DEFAULT
LOGSEVERITY_VERBOSE: Final = cef_log_severity_t.LOGSEVERITY_VERBOSE
LOGSEVERITY_DEBUG: Final = cef_log_severity_t.LOGSEVERITY_DEBUG
LOGSEVERITY_INFO: Final = cef_log_severity_t.LOGSEVERITY_INFO
LOGSEVERITY_WARNING: Final = cef_log_severity_t.LOGSEVERITY_WARNING
LOGSEVERITY_ERROR: Final = cef_log_severity_t.LOGSEVERITY_ERROR
LOGSEVERITY_FATAL: Final = cef_log_severity_t.LOGSEVERITY_FATAL
LOGSEVERITY_DISABLE: Final = cef_log_severity_t.LOGSEVERITY_DISABLE

class cef_log_items_t(enum.IntFlag):
    """
    Log items prepended to each log line.
    """

    LOG_ITEMS_DEFAULT = 0
    """
    Prepend the default list of items.
    """

    LOG_ITEMS_NONE = 1
    """
    Prepend no items.
    """

    LOG_ITEMS_FLAG_PROCESS_ID = 2
    """
    Prepend the process ID.
    """

    LOG_ITEMS_FLAG_THREAD_ID = 4
    """
    Prepend the thread ID.
    """

    LOG_ITEMS_FLAG_TIME_STAMP = 8
    """
    Prepend the timestamp.
    """

    LOG_ITEMS_FLAG_TICK_COUNT = 16
    """
    Prepend the tickcount.
    """

LOG_ITEMS_DEFAULT: Final = cef_log_items_t.LOG_ITEMS_DEFAULT
LOG_ITEMS_NONE: Final = cef_log_items_t.LOG_ITEMS_NONE
LOG_ITEMS_FLAG_PROCESS_ID: Final = cef_log_items_t.LOG_ITEMS_FLAG_PROCESS_ID
LOG_ITEMS_FLAG_THREAD_ID: Final = cef_log_items_t.LOG_ITEMS_FLAG_THREAD_ID
LOG_ITEMS_FLAG_TIME_STAMP: Final = cef_log_items_t.LOG_ITEMS_FLAG_TIME_STAMP
LOG_ITEMS_FLAG_TICK_COUNT: Final = cef_log_items_t.LOG_ITEMS_FLAG_TICK_COUNT

class cef_state_t(enum.IntEnum):
    """
    Represents the state of a setting.
    """

    STATE_DEFAULT = 0
    """
    Use the default state for the setting.
    """

    STATE_ENABLED = 1
    """
    Enable or allow the setting.
    """

    STATE_DISABLED = 2
    """
    Disable or disallow the setting.
    """

STATE_DEFAULT: Final = cef_state_t.STATE_DEFAULT
STATE_ENABLED: Final = cef_state_t.STATE_ENABLED
STATE_DISABLED: Final = cef_state_t.STATE_DISABLED

class cef_errorcode_t(enum.IntEnum):
    """
    Supported error code values. For the complete list of error values see
    "include/base/internal/cef_net_error_list.h".
    """

    ERR_NONE = 0
    """
    No error.
    """

    ERR_IO_PENDING = -1
    """
    An asynchronous IO operation is not yet complete.  This usually does not
    indicate a fatal error.  Typically this error will be generated as a
    notification to wait for some external notification that the IO operation
    finally completed.
    """

    ERR_FAILED = -2
    """
    A generic failure occurred.
    """

    ERR_ABORTED = -3
    """
    An operation was aborted (due to user action).
    """

    ERR_INVALID_ARGUMENT = -4
    """
    An argument to the function is incorrect.
    """

    ERR_INVALID_HANDLE = -5
    """
    The handle or file descriptor is invalid.
    """

    ERR_FILE_NOT_FOUND = -6
    """
    The file or directory cannot be found.
    """

    ERR_TIMED_OUT = -7
    """
    An operation timed out.
    """

    ERR_FILE_TOO_BIG = -8
    """
    The file is too large.
    """

    ERR_UNEXPECTED = -9
    """
    An unexpected error.  This may be caused by a programming mistake or an
    invalid assumption.
    """

    ERR_ACCESS_DENIED = -10
    """
    Permission to access a resource, other than the network, was denied.
    """

    ERR_NOT_IMPLEMENTED = -11
    """
    The operation failed because of unimplemented functionality.
    """

    ERR_INSUFFICIENT_RESOURCES = -12
    """
    There were not enough resources to complete the operation.
    """

    ERR_OUT_OF_MEMORY = -13
    """
    Memory allocation failed.
    """

    ERR_UPLOAD_FILE_CHANGED = -14
    """
    The file upload failed because the file's modification time was different
    from the expectation.
    """

    ERR_SOCKET_NOT_CONNECTED = -15
    """
    The socket is not connected.
    """

    ERR_FILE_EXISTS = -16
    """
    The file already exists.
    """

    ERR_FILE_PATH_TOO_LONG = -17
    """
    The path or file name is too long.
    """

    ERR_FILE_NO_SPACE = -18
    """
    Not enough room left on the disk.
    """

    ERR_FILE_VIRUS_INFECTED = -19
    """
    The file has a virus.
    """

    ERR_BLOCKED_BY_CLIENT = -20
    """
    The client chose to block the request.
    """

    ERR_NETWORK_CHANGED = -21
    """
    The network changed.
    """

    ERR_BLOCKED_BY_ADMINISTRATOR = -22
    """
    The request was blocked by the URL block list configured by the domain
    administrator.
    """

    ERR_SOCKET_IS_CONNECTED = -23
    """
    The socket is already connected.
    """

    ERR_UPLOAD_STREAM_REWIND_NOT_SUPPORTED = -25
    """
    The upload failed because the upload stream needed to be re-read, due to a
    retry or a redirect, but the upload stream doesn't support that operation.
    """

    ERR_CONTEXT_SHUT_DOWN = -26
    """
    The request failed because the URLRequestContext is shutting down, or has
    been shut down.
    """

    ERR_BLOCKED_BY_RESPONSE = -27
    """
    The request failed because the response was delivered along with requirements
    which are not met ('X-Frame-Options' and 'Content-Security-Policy' ancestor
    checks and 'Cross-Origin-Resource-Policy' for instance).
    """

    ERR_CLEARTEXT_NOT_PERMITTED = -29
    """
    The request was blocked by system policy disallowing some or all cleartext
    requests. Used for NetworkSecurityPolicy on Android.
    """

    ERR_BLOCKED_BY_CSP = -30
    """
    The request was blocked by a Content Security Policy
    """

    ERR_BLOCKED_BY_ORB = -32
    """
    The request was blocked by CORB or ORB.
    """

    ERR_NETWORK_ACCESS_REVOKED = -33
    """
    The request was blocked because it originated from a frame that has disabled
    network access.
    """

    ERR_BLOCKED_BY_FINGERPRINTING_PROTECTION = -34
    """
    The request was blocked by fingerprinting protections.
    """

    ERR_BLOCKED_IN_INCOGNITO_BY_ADMINISTRATOR = -35
    """
    The request was blocked by the Incognito Mode URL block list configured by
    the domain administrator.
    """

    ERR_LOCAL_NETWORK_PERMISSION_MISSING = -36
    """
    The request was blocked because the local network permission is missing.
    Note that this is different from BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS
    which is specifically for a CORS error code.
    """

    ERR_STRICT_ECH_REQUIRED = -37
    """
    The request was blocked because ECH is strictly required, but:
     - The client could not obtain a valid ECH configuration.
     - The server rejected the ECH, and the client failed to establish a new ECH
       connection after retrying with retry_configs.
    """

    ERR_CONNECTION_CLOSED = -100
    """
    A connection was closed (corresponding to a TCP FIN).
    """

    ERR_CONNECTION_RESET = -101
    """
    A connection was reset (corresponding to a TCP RST).
    """

    ERR_CONNECTION_REFUSED = -102
    """
    A connection attempt was refused.
    """

    ERR_CONNECTION_ABORTED = -103
    """
    A connection timed out as a result of not receiving an ACK for data sent.
    This can include a FIN packet that did not get ACK'd.
    """

    ERR_CONNECTION_FAILED = -104
    """
    A connection attempt failed.
    """

    ERR_NAME_NOT_RESOLVED = -105
    """
    The host name could not be resolved.
    """

    ERR_INTERNET_DISCONNECTED = -106
    """
    The Internet connection has been lost.
    """

    ERR_SSL_PROTOCOL_ERROR = -107
    """
    An SSL protocol error occurred.
    """

    ERR_ADDRESS_INVALID = -108
    """
    The IP address or port number is invalid (e.g., cannot connect to the IP
    address 0 or the port 0).
    """

    ERR_ADDRESS_UNREACHABLE = -109
    """
    The IP address is unreachable.  This usually means that there is no route to
    the specified host or network.
    """

    ERR_SSL_CLIENT_AUTH_CERT_NEEDED = -110
    """
    The server requested a client certificate for SSL client authentication.
    """

    ERR_TUNNEL_CONNECTION_FAILED = -111
    """
    A tunnel connection through the proxy could not be established. For more info
    see the comment on PROXY_UNABLE_TO_CONNECT_TO_DESTINATION.
    """

    ERR_SSL_VERSION_OR_CIPHER_MISMATCH = -113
    """
    The client and server don't support a common SSL protocol version or
    cipher suite.
    """

    ERR_SSL_RENEGOTIATION_REQUESTED = -114
    """
    The server requested a renegotiation (rehandshake).
    """

    ERR_PROXY_AUTH_UNSUPPORTED = -115
    """
    The proxy requested authentication (for tunnel establishment) with an
    unsupported method.
    """

    ERR_BAD_SSL_CLIENT_AUTH_CERT = -117
    """
    The SSL handshake failed because of a bad or missing client certificate.
    """

    ERR_CONNECTION_TIMED_OUT = -118
    """
    A connection attempt timed out.
    """

    ERR_HOST_RESOLVER_QUEUE_TOO_LARGE = -119
    """
    There are too many pending DNS resolves, so a request in the queue was
    aborted.
    """

    ERR_SOCKS_CONNECTION_FAILED = -120
    """
    Failed establishing a connection to the SOCKS proxy server for a target host.
    """

    ERR_SOCKS_CONNECTION_HOST_UNREACHABLE = -121
    """
    The SOCKS proxy server failed establishing connection to the target host
    because that host is unreachable.
    """

    ERR_ALPN_NEGOTIATION_FAILED = -122
    """
    The request to negotiate an alternate protocol failed.
    """

    ERR_SSL_NO_RENEGOTIATION = -123
    """
    The peer sent an SSL no_renegotiation alert message.
    """

    ERR_WINSOCK_UNEXPECTED_WRITTEN_BYTES = -124
    """
    Winsock sometimes reports more data written than passed.  This is probably
    due to a broken LSP.
    """

    ERR_SSL_DECOMPRESSION_FAILURE_ALERT = -125
    """
    An SSL peer sent us a fatal decompression_failure alert. This typically
    occurs when a peer selects DEFLATE compression in the mistaken belief that
    it supports it.
    """

    ERR_SSL_BAD_RECORD_MAC_ALERT = -126
    """
    An SSL peer sent us a fatal bad_record_mac alert. This has been observed
    from servers with buggy DEFLATE support.
    """

    ERR_PROXY_AUTH_REQUESTED = -127
    """
    The proxy requested authentication (for tunnel establishment).
    """

    ERR_PROXY_CONNECTION_FAILED = -130
    """
    Could not create a connection to the proxy server. An error occurred
    either in resolving its name, or in connecting a socket to it.
    Note that this does NOT include failures during the actual "CONNECT" method
    of an HTTP proxy.
    """

    ERR_MANDATORY_PROXY_CONFIGURATION_FAILED = -131
    """
    A mandatory proxy configuration could not be used. Currently this means
    that a mandatory PAC script could not be fetched, parsed or executed.
    """

    ERR_PRECONNECT_MAX_SOCKET_LIMIT = -133
    """
    We've hit the max socket limit for the socket pool while preconnecting.  We
    don't bother trying to preconnect more sockets.
    """

    ERR_SSL_CLIENT_AUTH_PRIVATE_KEY_ACCESS_DENIED = -134
    """
    The permission to use the SSL client certificate's private key was denied.
    """

    ERR_SSL_CLIENT_AUTH_CERT_NO_PRIVATE_KEY = -135
    """
    The SSL client certificate has no private key.
    """

    ERR_PROXY_CERTIFICATE_INVALID = -136
    """
    The certificate presented by the HTTPS Proxy was invalid.
    """

    ERR_NAME_RESOLUTION_FAILED = -137
    """
    An error occurred when trying to do a name resolution (DNS).
    """

    ERR_NETWORK_ACCESS_DENIED = -138
    """
    Permission to access the network was denied. This is used to distinguish
    errors that were most likely caused by a firewall from other access denied
    errors. See also ERR_ACCESS_DENIED.
    """

    ERR_TEMPORARILY_THROTTLED = -139
    """
    The request throttler module cancelled this request to avoid DDOS.
    """

    ERR_SSL_CLIENT_AUTH_SIGNATURE_FAILED = -141
    """
    We were unable to sign the CertificateVerify data of an SSL client auth
    handshake with the client certificate's private key.

    Possible causes for this include the user implicitly or explicitly
    denying access to the private key, the private key may not be valid for
    signing, the key may be relying on a cached handle which is no longer
    valid, or the CSP won't allow arbitrary data to be signed.
    """

    ERR_MSG_TOO_BIG = -142
    """
    The message was too large for the transport.  (for example a UDP message
    which exceeds size threshold).
    """

    ERR_WS_PROTOCOL_ERROR = -145
    """
    Websocket protocol error. Indicates that we are terminating the connection
    due to a malformed frame or other protocol violation.
    """

    ERR_ADDRESS_IN_USE = -147
    """
    Returned when attempting to bind an address that is already in use.
    """

    ERR_SSL_PINNED_KEY_NOT_IN_CERT_CHAIN = -150
    """
    The certificate didn't match the built-in public key pins for the host name.
    The pins are set in net/http/transport_security_state.cc and require that
    one of a set of public keys exist on the path from the leaf to the root.
    """

    ERR_CLIENT_AUTH_CERT_TYPE_UNSUPPORTED = -151
    """
    Server request for client certificate did not contain any types we support.
    """

    ERR_SSL_DECRYPT_ERROR_ALERT = -153
    """
    An SSL peer sent us a fatal decrypt_error alert. This typically occurs when
    a peer could not correctly verify a signature (in CertificateVerify or
    ServerKeyExchange) or validate a Finished message.
    """

    ERR_WS_THROTTLE_QUEUE_TOO_LARGE = -154
    """
    There are too many pending WebSocketJob instances, so the new job was not
    pushed to the queue.
    """

    ERR_SSL_SERVER_CERT_CHANGED = -156
    """
    The SSL server certificate changed in a renegotiation.
    """

    ERR_SSL_UNRECOGNIZED_NAME_ALERT = -159
    """
    The SSL server sent us a fatal unrecognized_name alert.
    """

    ERR_SOCKET_SET_RECEIVE_BUFFER_SIZE_ERROR = -160
    """
    Failed to set the socket's receive buffer size as requested.
    """

    ERR_SOCKET_SET_SEND_BUFFER_SIZE_ERROR = -161
    """
    Failed to set the socket's send buffer size as requested.
    """

    ERR_SOCKET_RECEIVE_BUFFER_SIZE_UNCHANGEABLE = -162
    """
    Failed to set the socket's receive buffer size as requested, despite success
    return code from setsockopt.
    """

    ERR_SOCKET_SEND_BUFFER_SIZE_UNCHANGEABLE = -163
    """
    Failed to set the socket's send buffer size as requested, despite success
    return code from setsockopt.
    """

    ERR_SSL_CLIENT_AUTH_CERT_BAD_FORMAT = -164
    """
    Failed to import a client certificate from the platform store into the SSL
    library.
    """

    ERR_ICANN_NAME_COLLISION = -166
    """
    Resolving a hostname to an IP address list included the IPv4 address
    "127.0.53.53". This is a special IP address which ICANN has recommended to
    indicate there was a name collision, and alert admins to a potential
    problem.
    """

    ERR_SSL_SERVER_CERT_BAD_FORMAT = -167
    """
    The SSL server presented a certificate which could not be decoded. This is
    not a certificate error code as no X509Certificate object is available. This
    error is fatal.
    """

    ERR_CT_STH_PARSING_FAILED = -168
    """
    Certificate Transparency: Received a signed tree head that failed to parse.
    """

    ERR_CT_STH_INCOMPLETE = -169
    """
    Certificate Transparency: Received a signed tree head whose JSON parsing was
    OK but was missing some of the fields.
    """

    ERR_UNABLE_TO_REUSE_CONNECTION_FOR_PROXY_AUTH = -170
    """
    The attempt to reuse a connection to send proxy auth credentials failed
    before the AuthController was used to generate credentials. The caller should
    reuse the controller with a new connection. This error is only used
    internally by the network stack.
    """

    ERR_CT_CONSISTENCY_PROOF_PARSING_FAILED = -171
    """
    Certificate Transparency: Failed to parse the received consistency proof.
    """

    ERR_SSL_OBSOLETE_CIPHER = -172
    """
    The SSL server required an unsupported cipher suite that has since been
    removed. This error will temporarily be signaled on a fallback for one or two
    releases immediately following a cipher suite's removal, after which the
    fallback will be removed.
    """

    ERR_WS_UPGRADE = -173
    """
    When a WebSocket handshake is done successfully and the connection has been
    upgraded, the URLRequest is cancelled with this error code.
    """

    ERR_READ_IF_READY_NOT_IMPLEMENTED = -174
    """
    Socket ReadIfReady support is not implemented. This error should not be user
    visible, because the normal Read() method is used as a fallback.
    """

    ERR_NO_BUFFER_SPACE = -176
    """
    No socket buffer space is available.
    """

    ERR_SSL_CLIENT_AUTH_NO_COMMON_ALGORITHMS = -177
    """
    There were no common signature algorithms between our client certificate
    private key and the server's preferences.
    """

    ERR_EARLY_DATA_REJECTED = -178
    """
    TLS 1.3 early data was rejected by the server. This will be received before
    any data is returned from the socket. The request should be retried with
    early data disabled.
    """

    ERR_WRONG_VERSION_ON_EARLY_DATA = -179
    """
    TLS 1.3 early data was offered, but the server responded with TLS 1.2 or
    earlier. This is an internal error code to account for a
    backwards-compatibility issue with early data and TLS 1.2. It will be
    received before any data is returned from the socket. The request should be
    retried with early data disabled.

    See https://tools.ietf.org/html/rfc8446#appendix-D.3 for details.
    """

    ERR_TLS13_DOWNGRADE_DETECTED = -180
    """
    TLS 1.3 was enabled, but a lower version was negotiated and the server
    returned a value indicating it supported TLS 1.3. This is part of a security
    check in TLS 1.3, but it may also indicate the user is behind a buggy
    TLS-terminating proxy which implemented TLS 1.2 incorrectly. (See
    https://crbug.com/boringssl/226.)
    """

    ERR_SSL_KEY_USAGE_INCOMPATIBLE = -181
    """
    The server's certificate has a keyUsage extension incompatible with the
    negotiated TLS key exchange method.
    """

    ERR_INVALID_ECH_CONFIG_LIST = -182
    """
    The ECHConfigList fetched over DNS cannot be parsed.
    """

    ERR_ECH_NOT_NEGOTIATED = -183
    """
    ECH was enabled, but the server was unable to decrypt the encrypted
    ClientHello.
    """

    ERR_ECH_FALLBACK_CERTIFICATE_INVALID = -184
    """
    ECH was enabled, the server was unable to decrypt the encrypted ClientHello,
    and additionally did not present a certificate valid for the public name.
    """

    ERR_PROXY_UNABLE_TO_CONNECT_TO_DESTINATION = -186
    """
    An attempt to proxy a request failed because the proxy wasn't able to
    successfully connect to the destination. This likely indicates an issue with
    the request itself (for instance, the hostname failed to resolve to an IP
    address or the destination server refused the connection). This error code
    is used to indicate that the error is outside the control of the proxy server
    and thus the proxy chain should not be marked as bad. This is in contrast to
    ERR_TUNNEL_CONNECTION_FAILED which is used for general purpose errors
    connecting to the proxy and by the proxy request response handling when a
    proxy delegate doesn't indicate via a different error code whether proxy
    fallback should occur. Note that for IP Protection proxies this error code
    causes the proxy to be marked as bad since the preference is to fail open for
    general purpose errors, but for other proxies this error does not cause the
    proxy to be marked as bad.
    """

    ERR_PROXY_DELEGATE_CANCELED_CONNECT_REQUEST = -187
    """
    Some implementations of ProxyDelegate query a separate entity to know whether
    it should cancel tunnel prior to:
    - The HTTP CONNECT requests being sent out
    - The HTTP CONNECT response being parsed by //net
    An example is CronetProxyDelegate: Cronet allows developers to decide whether
    the tunnel being established should be canceled.
    """

    ERR_PROXY_DELEGATE_CANCELED_CONNECT_RESPONSE = -188

    ERR_CERT_COMMON_NAME_INVALID = -200
    """
    The server responded with a certificate whose common name did not match
    the host name.  This could mean:

    1. An attacker has redirected our traffic to their server and is
       presenting a certificate for which they know the private key.

    2. The server is misconfigured and responding with the wrong cert.

    3. The user is on a wireless network and is being redirected to the
       network's login page.

    4. The OS has used a DNS search suffix and the server doesn't have
       a certificate for the abbreviated name in the address bar.
    """

    ERR_CERT_DATE_INVALID = -201
    """
    The server responded with a certificate that, by our clock, appears to
    either not yet be valid or to have expired.  This could mean:

    1. An attacker is presenting an old certificate for which they have
       managed to obtain the private key.

    2. The server is misconfigured and is not presenting a valid cert.

    3. Our clock is wrong.
    """

    ERR_CERT_AUTHORITY_INVALID = -202
    """
    The server responded with a certificate that is signed by an authority
    we don't trust.  The could mean:

    1. An attacker has substituted the real certificate for a cert that
       contains their public key and is signed by their cousin.

    2. The server operator has a legitimate certificate from a CA we don't
       know about, but should trust.

    3. The server is presenting a self-signed certificate, providing no
       defense against active attackers (but foiling passive attackers).
    """

    ERR_CERT_CONTAINS_ERRORS = -203
    """
    The server responded with a certificate that contains errors.
    This error is not recoverable.

    MSDN describes this error as follows:
      "The SSL certificate contains errors."
    NOTE: It's unclear how this differs from ERR_CERT_INVALID. For consistency,
    use that code instead of this one from now on.
    """

    ERR_CERT_NO_REVOCATION_MECHANISM = -204
    """
    The certificate has no mechanism for determining if it is revoked.  In
    effect, this certificate cannot be revoked.
    """

    ERR_CERT_UNABLE_TO_CHECK_REVOCATION = -205
    """
    Revocation information for the security certificate for this site is not
    available.  This could mean:

    1. An attacker has compromised the private key in the certificate and is
       blocking our attempt to find out that the cert was revoked.

    2. The certificate is unrevoked, but the revocation server is busy or
       unavailable.
    """

    ERR_CERT_REVOKED = -206
    """
    The server responded with a certificate has been revoked.
    We have the capability to ignore this error, but it is probably not the
    thing to do.
    """

    ERR_CERT_INVALID = -207
    """
    The server responded with a certificate that is invalid.
    This error is not recoverable.

    MSDN describes this error as follows:
      "The SSL certificate is invalid."
    """

    ERR_CERT_WEAK_SIGNATURE_ALGORITHM = -208
    """
    The server responded with a certificate that is signed using a weak
    signature algorithm.
    """

    ERR_CERT_NON_UNIQUE_NAME = -210
    """
    The host name specified in the certificate is not unique.
    """

    ERR_CERT_WEAK_KEY = -211
    """
    The server responded with a certificate that contains a weak key (e.g.
    a too-small RSA key).
    """

    ERR_CERT_NAME_CONSTRAINT_VIOLATION = -212
    """
    The certificate claimed DNS names that are in violation of name constraints.
    """

    ERR_CERT_VALIDITY_TOO_LONG = -213
    """
    The certificate's validity period is too long.
    """

    ERR_CERTIFICATE_TRANSPARENCY_REQUIRED = -214
    """
    Certificate Transparency was required for this connection, but the server
    did not provide CT information that complied with the policy.
    """

    ERR_CERT_KNOWN_INTERCEPTION_BLOCKED = -217
    """
    The certificate is known to be used for interception by an entity other
    the device owner.
    """

    ERR_CERT_SELF_SIGNED_LOCAL_NETWORK = -219
    """
    The certificate is self signed and it's being used for either an RFC1918 IP
    literal URL, or a url ending in .local.
    """

    ERR_CERT_END = -220
    """
    The value immediately past the last certificate error code.
    """

    ERR_INVALID_URL = -300
    """
    The URL is invalid.
    """

    ERR_DISALLOWED_URL_SCHEME = -301
    """
    The scheme of the URL is disallowed.
    """

    ERR_UNKNOWN_URL_SCHEME = -302
    """
    The scheme of the URL is unknown.
    """

    ERR_INVALID_REDIRECT = -303
    """
    Attempting to load an URL resulted in a redirect to an invalid URL.
    """

    ERR_TOO_MANY_REDIRECTS = -310
    """
    Attempting to load an URL resulted in too many redirects.
    """

    ERR_UNSAFE_REDIRECT = -311
    """
    Attempting to load an URL resulted in an unsafe redirect (e.g., a redirect
    to file:// is considered unsafe).
    """

    ERR_UNSAFE_PORT = -312
    """
    Attempting to load an URL with an unsafe port number.  These are port
    numbers that correspond to services, which are not robust to spurious input
    that may be constructed as a result of an allowed web construct (e.g., HTTP
    looks a lot like SMTP, so form submission to port 25 is denied).
    """

    ERR_INVALID_RESPONSE = -320
    """
    The server's response was invalid.
    """

    ERR_INVALID_CHUNKED_ENCODING = -321
    """
    Error in chunked transfer encoding.
    """

    ERR_METHOD_NOT_SUPPORTED = -322
    """
    The server did not support the request method.
    """

    ERR_UNEXPECTED_PROXY_AUTH = -323
    """
    The response was 407 (Proxy Authentication Required), yet we did not send
    the request to a proxy.
    """

    ERR_EMPTY_RESPONSE = -324
    """
    The server closed the connection without sending any data.
    """

    ERR_RESPONSE_HEADERS_TOO_BIG = -325
    """
    The headers section of the response is too large.
    """

    ERR_PAC_SCRIPT_FAILED = -327
    """
    The evaluation of the PAC script failed.
    """

    ERR_REQUEST_RANGE_NOT_SATISFIABLE = -328
    """
    The response was 416 (Requested range not satisfiable) and the server cannot
    satisfy the range requested.
    """

    ERR_MALFORMED_IDENTITY = -329
    """
    The identity used for authentication is invalid.
    """

    ERR_CONTENT_DECODING_FAILED = -330
    """
    Content decoding of the response body failed.
    """

    ERR_NETWORK_IO_SUSPENDED = -331
    """
    An operation could not be completed because all network IO
    is suspended.
    """

    ERR_NO_SUPPORTED_PROXIES = -336
    """
    There are no supported proxies in the provided list.
    """

    ERR_HTTP2_PROTOCOL_ERROR = -337
    """
    There is an HTTP/2 protocol error.
    """

    ERR_INVALID_AUTH_CREDENTIALS = -338
    """
    Credentials could not be established during HTTP Authentication.
    """

    ERR_UNSUPPORTED_AUTH_SCHEME = -339
    """
    An HTTP Authentication scheme was tried which is not supported on this
    machine.
    """

    ERR_ENCODING_DETECTION_FAILED = -340
    """
    Detecting the encoding of the response failed.
    """

    ERR_MISSING_AUTH_CREDENTIALS = -341
    """
    (GSSAPI) No Kerberos credentials were available during HTTP Authentication.
    """

    ERR_UNEXPECTED_SECURITY_LIBRARY_STATUS = -342
    """
    An unexpected, but documented, SSPI or GSSAPI status code was returned.
    """

    ERR_MISCONFIGURED_AUTH_ENVIRONMENT = -343
    """
    The environment was not set up correctly for authentication (for
    example, no KDC could be found or the principal is unknown.
    """

    ERR_UNDOCUMENTED_SECURITY_LIBRARY_STATUS = -344
    """
    An undocumented SSPI or GSSAPI status code was returned.
    """

    ERR_RESPONSE_BODY_TOO_BIG_TO_DRAIN = -345
    """
    The HTTP response was too big to drain.
    """

    ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_LENGTH = -346
    """
    The HTTP response contained multiple distinct Content-Length headers.
    """

    ERR_INCOMPLETE_HTTP2_HEADERS = -347
    """
    HTTP/2 headers have been received, but not all of them - status or version
    headers are missing, so we're expecting additional frames to complete them.
    """

    ERR_PAC_NOT_IN_DHCP = -348
    """
    No PAC URL configuration could be retrieved from DHCP. This can indicate
    either a failure to retrieve the DHCP configuration, or that there was no
    PAC URL configured in DHCP.
    """

    ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_DISPOSITION = -349
    """
    The HTTP response contained multiple Content-Disposition headers.
    """

    ERR_RESPONSE_HEADERS_MULTIPLE_LOCATION = -350
    """
    The HTTP response contained multiple Location headers.
    """

    ERR_HTTP2_SERVER_REFUSED_STREAM = -351
    """
    HTTP/2 server refused the request without processing, and sent either a
    GOAWAY frame with error code NO_ERROR and Last-Stream-ID lower than the
    stream id corresponding to the request indicating that this request has not
    been processed yet, or a RST_STREAM frame with error code REFUSED_STREAM.
    Client MAY retry (on a different connection).  See RFC7540 Section 8.1.4.
    """

    ERR_HTTP2_PING_FAILED = -352
    """
    HTTP/2 server didn't respond to the PING message.
    """

    ERR_CONTENT_LENGTH_MISMATCH = -354
    """
    The HTTP response body transferred fewer bytes than were advertised by the
    Content-Length header when the connection is closed.
    """

    ERR_INCOMPLETE_CHUNKED_ENCODING = -355
    """
    The HTTP response body is transferred with Chunked-Encoding, but the
    terminating zero-length chunk was never sent when the connection is closed.
    """

    ERR_QUIC_PROTOCOL_ERROR = -356
    """
    There is a QUIC protocol error.
    """

    ERR_RESPONSE_HEADERS_TRUNCATED = -357
    """
    The HTTP headers were truncated by an EOF.
    """

    ERR_QUIC_HANDSHAKE_FAILED = -358
    """
    The QUIC crypto handshake failed.  This means that the server was unable
    to read any requests sent, so they may be resent.
    """

    ERR_HTTP2_INADEQUATE_TRANSPORT_SECURITY = -360
    """
    Transport security is inadequate for the HTTP/2 version.
    """

    ERR_HTTP2_FLOW_CONTROL_ERROR = -361
    """
    The peer violated HTTP/2 flow control.
    """

    ERR_HTTP2_FRAME_SIZE_ERROR = -362
    """
    The peer sent an improperly sized HTTP/2 frame.
    """

    ERR_HTTP2_COMPRESSION_ERROR = -363
    """
    Decoding or encoding of compressed HTTP/2 headers failed.
    """

    ERR_PROXY_AUTH_REQUESTED_WITH_NO_CONNECTION = -364
    """
    Proxy Auth Requested without a valid Client Socket Handle.
    """

    ERR_HTTP_1_1_REQUIRED = -365
    """
    HTTP_1_1_REQUIRED error code received on HTTP/2 session.
    """

    ERR_PROXY_HTTP_1_1_REQUIRED = -366
    """
    HTTP_1_1_REQUIRED error code received on HTTP/2 session to proxy.
    """

    ERR_PAC_SCRIPT_TERMINATED = -367
    """
    The PAC script terminated fatally and must be reloaded.
    """

    ERR_INVALID_HTTP_RESPONSE = -370
    """
    The server was expected to return an HTTP/1.x response, but did not. Rather
    than treat it as HTTP/0.9, this error is returned.
    """

    ERR_CONTENT_DECODING_INIT_FAILED = -371
    """
    Initializing content decoding failed.
    """

    ERR_HTTP2_RST_STREAM_NO_ERROR_RECEIVED = -372
    """
    Received HTTP/2 RST_STREAM frame with NO_ERROR error code.  This error should
    be handled internally by HTTP/2 code, and should not make it above the
    SpdyStream layer.
    """

    ERR_TOO_MANY_RETRIES = -375
    """
    An HTTP transaction was retried too many times due for authentication or
    invalid certificates. This may be due to a bug in the net stack that would
    otherwise infinite loop, or if the server or proxy continually requests fresh
    credentials or presents a fresh invalid certificate.
    """

    ERR_HTTP2_STREAM_CLOSED = -376
    """
    Received an HTTP/2 frame on a closed stream.
    """

    ERR_HTTP_RESPONSE_CODE_FAILURE = -379
    """
    The server returned a non-2xx HTTP response code.

    Note that this error is only used by certain APIs that interpret the HTTP
    response itself. URLRequest for instance just passes most non-2xx
    response back as success.
    """

    ERR_QUIC_CERT_ROOT_NOT_KNOWN = -380
    """
    The certificate presented on a QUIC connection does not chain to a known root
    and the origin connected to is not on a list of domains where unknown roots
    are allowed.
    """

    ERR_QUIC_GOAWAY_REQUEST_CAN_BE_RETRIED = -381
    """
    A GOAWAY frame has been received indicating that the request has not been
    processed and is therefore safe to retry on a different connection.
    """

    ERR_TOO_MANY_ACCEPT_CH_RESTARTS = -382
    """
    The ACCEPT_CH restart has been triggered too many times
    """

    ERR_INCONSISTENT_IP_ADDRESS_SPACE = -383
    """
    The IP address space of the remote endpoint differed from the previous
    observed value during the same request. Any cache entry for the affected
    request should be invalidated.
    """

    ERR_CACHED_IP_ADDRESS_SPACE_BLOCKED_BY_LOCAL_NETWORK_ACCESS_POLICY = -384
    """
    The IP address space of the cached remote endpoint is blocked by private
    network access check.
    """

    ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS = -385
    """
    The connection is blocked by private network access checks.
    """

    ERR_ZSTD_WINDOW_SIZE_TOO_BIG = -386
    """
    Content decoding failed due to the zstd window size being too big (over 8MB).
    """

    ERR_DICTIONARY_LOAD_FAILED = -387
    """
    The compression dictionary cannot be loaded.
    """

    ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER = -388
    """
    The header of dictionary compressed stream does not match the expected value.
    """

    ERR_CACHE_MISS = -400
    """
    The cache does not have the requested entry.
    """

    ERR_CACHE_READ_FAILURE = -401
    """
    Unable to read from the disk cache.
    """

    ERR_CACHE_WRITE_FAILURE = -402
    """
    Unable to write to the disk cache.
    """

    ERR_CACHE_OPERATION_NOT_SUPPORTED = -403
    """
    The operation is not supported for this entry.
    """

    ERR_CACHE_OPEN_FAILURE = -404
    """
    The disk cache is unable to open this entry.
    """

    ERR_CACHE_CREATE_FAILURE = -405
    """
    The disk cache is unable to create this entry.
    """

    ERR_CACHE_RACE = -406
    """
    Multiple transactions are racing to create disk cache entries. This is an
    internal error returned from the HttpCache to the HttpCacheTransaction that
    tells the transaction to restart the entry-creation logic because the state
    of the cache has changed.
    """

    ERR_CACHE_CHECKSUM_READ_FAILURE = -407
    """
    The cache was unable to read a checksum record on an entry. This can be
    returned from attempts to read from the cache. It is an internal error,
    returned by the SimpleCache backend, but not by any URLRequest methods
    or members.
    """

    ERR_CACHE_CHECKSUM_MISMATCH = -408
    """
    The cache found an entry with an invalid checksum. This can be returned from
    attempts to read from the cache. It is an internal error, returned by the
    SimpleCache backend, but not by any URLRequest methods or members.
    """

    ERR_CACHE_LOCK_TIMEOUT = -409
    """
    Internal error code for the HTTP cache. The cache lock timeout has fired.
    """

    ERR_CACHE_AUTH_FAILURE_AFTER_READ = -410
    """
    Received a challenge after the transaction has read some data, and the
    credentials aren't available.  There isn't a way to get them at that point.
    """

    ERR_CACHE_ENTRY_NOT_SUITABLE = -411
    """
    Internal not-quite error code for the HTTP cache. In-memory hints suggest
    that the cache entry would not have been usable with the transaction's
    current configuration (e.g. load flags, mode, etc.)
    """

    ERR_CACHE_DOOM_FAILURE = -412
    """
    The disk cache is unable to doom this entry.
    """

    ERR_CACHE_OPEN_OR_CREATE_FAILURE = -413
    """
    The disk cache is unable to open or create this entry.
    """

    ERR_CACHE_COMPRESSION_FAILURE = -414
    """
    Zstd compression of a cache entry body failed.
    """

    ERR_INSECURE_RESPONSE = -501
    """
    The server's response was insecure (e.g. there was a cert error).
    """

    ERR_NO_PRIVATE_KEY_FOR_CERT = -502
    """
    An attempt to import a client certificate failed, as the user's key
    database lacked a corresponding private key.
    """

    ERR_ADD_USER_CERT_FAILED = -503
    """
    An error adding a certificate to the OS certificate database.
    """

    ERR_INVALID_SIGNED_EXCHANGE = -504
    """
    An error occurred while handling a signed exchange.
    """

    ERR_INVALID_WEB_BUNDLE = -505
    """
    An error occurred while handling a Web Bundle source.
    """

    ERR_TRUST_TOKEN_OPERATION_FAILED = -506
    """
    A Trust Tokens protocol operation-executing request failed for one of a
    number of reasons (precondition failure, internal error, bad response).
    """

    ERR_TRUST_TOKEN_OPERATION_SUCCESS_WITHOUT_SENDING_REQUEST = -507
    """
    When handling a Trust Tokens protocol operation-executing request, the system
    was able to execute the request's Trust Tokens operation without sending the
    request to its destination: for instance, the results could have been present
    in a local cache (for redemption) or the operation could have been diverted
    to a local provider (for "platform-provided" issuance).
    """

    ERR_HTTPENGINE_PROVIDER_IN_USE = -508
    """
    This is a placeholder value that should never be used within //net.

    When Cronet APIs are being backed by HttpEngine (i.e., HttpEngineProvider is
    being used), org.chromium.net.NetworkException#getCronetInternalErrorCode is
    not supported (android.net.http.NetworkException#getCronetInternalErrorCode
    does not exist). In this scenario, getCronetInternalErrorCode will always
    return this error. This is a first step towards the deprecation of
    getCronetInternalErrorCode.

    Temporarily terminate, then restart, ITTT to avoid unsupported nesting.
    LINT.ThenChange(
         //tools/metrics/histograms/enums.xml:HTTPResponseAndNetErrorCodes,
         //tools/metrics/histograms/enums.xml:NetErrorCodes,
    )
    LINT.IfChange(HTTPENGINE_PROVIDER_IN_USE)
    """

    ERR_PKCS12_IMPORT_BAD_PASSWORD = -701
    """
    PKCS #12 import failed due to incorrect password.
    """

    ERR_PKCS12_IMPORT_FAILED = -702
    """
    PKCS #12 import failed due to other error.
    """

    ERR_IMPORT_CA_CERT_NOT_CA = -703
    """
    CA import failed - not a CA cert.
    """

    ERR_IMPORT_CERT_ALREADY_EXISTS = -704
    """
    Import failed - certificate already exists in database.
    Note it's a little weird this is an error but reimporting a PKCS12 is ok
    (no-op).  That's how Mozilla does it, though.
    """

    ERR_IMPORT_CA_CERT_FAILED = -705
    """
    CA import failed due to some other error.
    """

    ERR_IMPORT_SERVER_CERT_FAILED = -706
    """
    Server certificate import failed due to some internal error.
    """

    ERR_PKCS12_IMPORT_INVALID_MAC = -707
    """
    PKCS #12 import failed due to invalid MAC.
    """

    ERR_PKCS12_IMPORT_INVALID_FILE = -708
    """
    PKCS #12 import failed due to invalid/corrupt file.
    """

    ERR_PKCS12_IMPORT_UNSUPPORTED = -709
    """
    PKCS #12 import failed due to unsupported features.
    """

    ERR_KEY_GENERATION_FAILED = -710
    """
    Key generation failed.
    """

    ERR_PRIVATE_KEY_EXPORT_FAILED = -712
    """
    Failure to export private key.
    """

    ERR_SELF_SIGNED_CERT_GENERATION_FAILED = -713
    """
    Self-signed certificate generation failed.
    """

    ERR_CERT_DATABASE_CHANGED = -714
    """
    The certificate database changed in some way.
    """

    ERR_CERT_VERIFIER_CHANGED = -716
    """
    The certificate verifier configuration changed in some way.
    """

    ERR_DNS_MALFORMED_RESPONSE = -800
    """
    DNS resolver received a malformed response.
    """

    ERR_DNS_SERVER_REQUIRES_TCP = -801
    """
    DNS server requires TCP
    """

    ERR_DNS_TIMED_OUT = -803
    """
    DNS transaction timed out.
    """

    ERR_DNS_CACHE_MISS = -804
    """
    The entry was not found in cache or other local sources, for lookups where
    only local sources were queried.
    TODO(ericorth): Consider renaming to DNS_LOCAL_MISS or something like that as
    the cache is not necessarily queried either.
    """

    ERR_DNS_SEARCH_EMPTY = -805
    """
    Suffix search list rules prevent resolution of the given host name.
    """

    ERR_DNS_SORT_ERROR = -806
    """
    Failed to sort addresses according to RFC3484.
    """

    ERR_DNS_SECURE_RESOLVER_HOSTNAME_RESOLUTION_FAILED = -808
    """
    Failed to resolve the hostname of a DNS-over-HTTPS server.
    """

    ERR_DNS_NAME_HTTPS_ONLY = -809
    """
    DNS identified the request as disallowed for insecure connection (http/ws).
    Error should be handled as if an HTTP redirect was received to redirect to
    https or wss.
    """

    ERR_DNS_REQUEST_CANCELLED = -810
    """
    All DNS requests associated with this job have been cancelled.
    """

    ERR_DNS_NO_MATCHING_SUPPORTED_ALPN = -811
    """
    The hostname resolution of HTTPS record was expected to be resolved with
    alpn values of supported protocols, but did not.
    """

    ERR_DNS_SECURE_PROBE_RECORD_INVALID = -814
    """
    When checking whether secure DNS can be used, the response returned for the
    requested probe record either had no answer or was invalid.
    """

    ERR_DNS_CACHE_INVALIDATION_IN_PROGRESS = -815
    """
    Returned when DNS cache invalidation is in progress. This is a
    transient error. Callers may want to retry later.
    """

    ERR_DNS_FORMAT_ERROR = -816
    """
    The DNS server responded with a format error response code.
    """

    ERR_DNS_SERVER_FAILURE = -817
    """
    The DNS server responded with a server failure response code.
    """

    ERR_DNS_NOT_IMPLEMENTED = -818
    """
    The DNS server responded that the query type is not implemented.
    """

    ERR_DNS_REFUSED = -819
    """
    The DNS server responded that the request was refused.
    """

    ERR_DNS_OTHER_FAILURE = -820
    """
    The DNS server responded with an rcode indicating that the request failed,
    but the rcode is not one that we have a specific error code for. In other
    words, the rcode was not one of the following:
    - NOERR
    - FORMERR
    - SERVFAIL
    - NXDOMAIN
    - NOTIMP
    - REFUSED
    """

    ERR_BLOB_INVALID_CONSTRUCTION_ARGUMENTS = -900
    """
    The construction arguments are invalid. This is considered a bad IPC.
    """

    ERR_BLOB_OUT_OF_MEMORY = -901
    """
    We don't have enough memory for the blob.
    """

    ERR_BLOB_FILE_WRITE_FAILED = -902
    """
    We couldn't create or write to a file. File system error, like a full disk.
    """

    ERR_BLOB_SOURCE_DIED_IN_TRANSIT = -903
    """
    The renderer was destroyed while data was in transit.
    """

    ERR_BLOB_DEREFERENCED_WHILE_BUILDING = -904
    """
    The renderer destructed the blob before it was done transferring, and there
    were no outstanding references (no one is waiting to read) to keep the
    blob alive.
    """

    ERR_BLOB_REFERENCED_BLOB_BROKEN = -905
    """
    A blob that we referenced during construction is broken, or a browser-side
    builder tries to build a blob with a blob reference that isn't finished
    constructing.
    """

    ERR_BLOB_REFERENCED_FILE_UNAVAILABLE = -906
    """
    A file that we referenced during construction is not accessible to the
    renderer trying to create the blob.
    """

ERR_NONE: Final = cef_errorcode_t.ERR_NONE
ERR_IO_PENDING: Final = cef_errorcode_t.ERR_IO_PENDING
ERR_FAILED: Final = cef_errorcode_t.ERR_FAILED
ERR_ABORTED: Final = cef_errorcode_t.ERR_ABORTED
ERR_INVALID_ARGUMENT: Final = cef_errorcode_t.ERR_INVALID_ARGUMENT
ERR_INVALID_HANDLE: Final = cef_errorcode_t.ERR_INVALID_HANDLE
ERR_FILE_NOT_FOUND: Final = cef_errorcode_t.ERR_FILE_NOT_FOUND
ERR_TIMED_OUT: Final = cef_errorcode_t.ERR_TIMED_OUT
ERR_FILE_TOO_BIG: Final = cef_errorcode_t.ERR_FILE_TOO_BIG
ERR_UNEXPECTED: Final = cef_errorcode_t.ERR_UNEXPECTED
ERR_ACCESS_DENIED: Final = cef_errorcode_t.ERR_ACCESS_DENIED
ERR_NOT_IMPLEMENTED: Final = cef_errorcode_t.ERR_NOT_IMPLEMENTED
ERR_INSUFFICIENT_RESOURCES: Final = cef_errorcode_t.ERR_INSUFFICIENT_RESOURCES
ERR_OUT_OF_MEMORY: Final = cef_errorcode_t.ERR_OUT_OF_MEMORY
ERR_UPLOAD_FILE_CHANGED: Final = cef_errorcode_t.ERR_UPLOAD_FILE_CHANGED
ERR_SOCKET_NOT_CONNECTED: Final = cef_errorcode_t.ERR_SOCKET_NOT_CONNECTED
ERR_FILE_EXISTS: Final = cef_errorcode_t.ERR_FILE_EXISTS
ERR_FILE_PATH_TOO_LONG: Final = cef_errorcode_t.ERR_FILE_PATH_TOO_LONG
ERR_FILE_NO_SPACE: Final = cef_errorcode_t.ERR_FILE_NO_SPACE
ERR_FILE_VIRUS_INFECTED: Final = cef_errorcode_t.ERR_FILE_VIRUS_INFECTED
ERR_BLOCKED_BY_CLIENT: Final = cef_errorcode_t.ERR_BLOCKED_BY_CLIENT
ERR_NETWORK_CHANGED: Final = cef_errorcode_t.ERR_NETWORK_CHANGED
ERR_BLOCKED_BY_ADMINISTRATOR: Final = cef_errorcode_t.ERR_BLOCKED_BY_ADMINISTRATOR
ERR_SOCKET_IS_CONNECTED: Final = cef_errorcode_t.ERR_SOCKET_IS_CONNECTED
ERR_UPLOAD_STREAM_REWIND_NOT_SUPPORTED: Final = (
    cef_errorcode_t.ERR_UPLOAD_STREAM_REWIND_NOT_SUPPORTED
)
ERR_CONTEXT_SHUT_DOWN: Final = cef_errorcode_t.ERR_CONTEXT_SHUT_DOWN
ERR_BLOCKED_BY_RESPONSE: Final = cef_errorcode_t.ERR_BLOCKED_BY_RESPONSE
ERR_CLEARTEXT_NOT_PERMITTED: Final = cef_errorcode_t.ERR_CLEARTEXT_NOT_PERMITTED
ERR_BLOCKED_BY_CSP: Final = cef_errorcode_t.ERR_BLOCKED_BY_CSP
ERR_BLOCKED_BY_ORB: Final = cef_errorcode_t.ERR_BLOCKED_BY_ORB
ERR_NETWORK_ACCESS_REVOKED: Final = cef_errorcode_t.ERR_NETWORK_ACCESS_REVOKED
ERR_BLOCKED_BY_FINGERPRINTING_PROTECTION: Final = (
    cef_errorcode_t.ERR_BLOCKED_BY_FINGERPRINTING_PROTECTION
)
ERR_BLOCKED_IN_INCOGNITO_BY_ADMINISTRATOR: Final = (
    cef_errorcode_t.ERR_BLOCKED_IN_INCOGNITO_BY_ADMINISTRATOR
)
ERR_LOCAL_NETWORK_PERMISSION_MISSING: Final = cef_errorcode_t.ERR_LOCAL_NETWORK_PERMISSION_MISSING
ERR_STRICT_ECH_REQUIRED: Final = cef_errorcode_t.ERR_STRICT_ECH_REQUIRED
ERR_CONNECTION_CLOSED: Final = cef_errorcode_t.ERR_CONNECTION_CLOSED
ERR_CONNECTION_RESET: Final = cef_errorcode_t.ERR_CONNECTION_RESET
ERR_CONNECTION_REFUSED: Final = cef_errorcode_t.ERR_CONNECTION_REFUSED
ERR_CONNECTION_ABORTED: Final = cef_errorcode_t.ERR_CONNECTION_ABORTED
ERR_CONNECTION_FAILED: Final = cef_errorcode_t.ERR_CONNECTION_FAILED
ERR_NAME_NOT_RESOLVED: Final = cef_errorcode_t.ERR_NAME_NOT_RESOLVED
ERR_INTERNET_DISCONNECTED: Final = cef_errorcode_t.ERR_INTERNET_DISCONNECTED
ERR_SSL_PROTOCOL_ERROR: Final = cef_errorcode_t.ERR_SSL_PROTOCOL_ERROR
ERR_ADDRESS_INVALID: Final = cef_errorcode_t.ERR_ADDRESS_INVALID
ERR_ADDRESS_UNREACHABLE: Final = cef_errorcode_t.ERR_ADDRESS_UNREACHABLE
ERR_SSL_CLIENT_AUTH_CERT_NEEDED: Final = cef_errorcode_t.ERR_SSL_CLIENT_AUTH_CERT_NEEDED
ERR_TUNNEL_CONNECTION_FAILED: Final = cef_errorcode_t.ERR_TUNNEL_CONNECTION_FAILED
ERR_SSL_VERSION_OR_CIPHER_MISMATCH: Final = cef_errorcode_t.ERR_SSL_VERSION_OR_CIPHER_MISMATCH
ERR_SSL_RENEGOTIATION_REQUESTED: Final = cef_errorcode_t.ERR_SSL_RENEGOTIATION_REQUESTED
ERR_PROXY_AUTH_UNSUPPORTED: Final = cef_errorcode_t.ERR_PROXY_AUTH_UNSUPPORTED
ERR_BAD_SSL_CLIENT_AUTH_CERT: Final = cef_errorcode_t.ERR_BAD_SSL_CLIENT_AUTH_CERT
ERR_CONNECTION_TIMED_OUT: Final = cef_errorcode_t.ERR_CONNECTION_TIMED_OUT
ERR_HOST_RESOLVER_QUEUE_TOO_LARGE: Final = cef_errorcode_t.ERR_HOST_RESOLVER_QUEUE_TOO_LARGE
ERR_SOCKS_CONNECTION_FAILED: Final = cef_errorcode_t.ERR_SOCKS_CONNECTION_FAILED
ERR_SOCKS_CONNECTION_HOST_UNREACHABLE: Final = cef_errorcode_t.ERR_SOCKS_CONNECTION_HOST_UNREACHABLE
ERR_ALPN_NEGOTIATION_FAILED: Final = cef_errorcode_t.ERR_ALPN_NEGOTIATION_FAILED
ERR_SSL_NO_RENEGOTIATION: Final = cef_errorcode_t.ERR_SSL_NO_RENEGOTIATION
ERR_WINSOCK_UNEXPECTED_WRITTEN_BYTES: Final = cef_errorcode_t.ERR_WINSOCK_UNEXPECTED_WRITTEN_BYTES
ERR_SSL_DECOMPRESSION_FAILURE_ALERT: Final = cef_errorcode_t.ERR_SSL_DECOMPRESSION_FAILURE_ALERT
ERR_SSL_BAD_RECORD_MAC_ALERT: Final = cef_errorcode_t.ERR_SSL_BAD_RECORD_MAC_ALERT
ERR_PROXY_AUTH_REQUESTED: Final = cef_errorcode_t.ERR_PROXY_AUTH_REQUESTED
ERR_PROXY_CONNECTION_FAILED: Final = cef_errorcode_t.ERR_PROXY_CONNECTION_FAILED
ERR_MANDATORY_PROXY_CONFIGURATION_FAILED: Final = (
    cef_errorcode_t.ERR_MANDATORY_PROXY_CONFIGURATION_FAILED
)
ERR_PRECONNECT_MAX_SOCKET_LIMIT: Final = cef_errorcode_t.ERR_PRECONNECT_MAX_SOCKET_LIMIT
ERR_SSL_CLIENT_AUTH_PRIVATE_KEY_ACCESS_DENIED: Final = (
    cef_errorcode_t.ERR_SSL_CLIENT_AUTH_PRIVATE_KEY_ACCESS_DENIED
)
ERR_SSL_CLIENT_AUTH_CERT_NO_PRIVATE_KEY: Final = (
    cef_errorcode_t.ERR_SSL_CLIENT_AUTH_CERT_NO_PRIVATE_KEY
)
ERR_PROXY_CERTIFICATE_INVALID: Final = cef_errorcode_t.ERR_PROXY_CERTIFICATE_INVALID
ERR_NAME_RESOLUTION_FAILED: Final = cef_errorcode_t.ERR_NAME_RESOLUTION_FAILED
ERR_NETWORK_ACCESS_DENIED: Final = cef_errorcode_t.ERR_NETWORK_ACCESS_DENIED
ERR_TEMPORARILY_THROTTLED: Final = cef_errorcode_t.ERR_TEMPORARILY_THROTTLED
ERR_SSL_CLIENT_AUTH_SIGNATURE_FAILED: Final = cef_errorcode_t.ERR_SSL_CLIENT_AUTH_SIGNATURE_FAILED
ERR_MSG_TOO_BIG: Final = cef_errorcode_t.ERR_MSG_TOO_BIG
ERR_WS_PROTOCOL_ERROR: Final = cef_errorcode_t.ERR_WS_PROTOCOL_ERROR
ERR_ADDRESS_IN_USE: Final = cef_errorcode_t.ERR_ADDRESS_IN_USE
ERR_SSL_PINNED_KEY_NOT_IN_CERT_CHAIN: Final = cef_errorcode_t.ERR_SSL_PINNED_KEY_NOT_IN_CERT_CHAIN
ERR_CLIENT_AUTH_CERT_TYPE_UNSUPPORTED: Final = cef_errorcode_t.ERR_CLIENT_AUTH_CERT_TYPE_UNSUPPORTED
ERR_SSL_DECRYPT_ERROR_ALERT: Final = cef_errorcode_t.ERR_SSL_DECRYPT_ERROR_ALERT
ERR_WS_THROTTLE_QUEUE_TOO_LARGE: Final = cef_errorcode_t.ERR_WS_THROTTLE_QUEUE_TOO_LARGE
ERR_SSL_SERVER_CERT_CHANGED: Final = cef_errorcode_t.ERR_SSL_SERVER_CERT_CHANGED
ERR_SSL_UNRECOGNIZED_NAME_ALERT: Final = cef_errorcode_t.ERR_SSL_UNRECOGNIZED_NAME_ALERT
ERR_SOCKET_SET_RECEIVE_BUFFER_SIZE_ERROR: Final = (
    cef_errorcode_t.ERR_SOCKET_SET_RECEIVE_BUFFER_SIZE_ERROR
)
ERR_SOCKET_SET_SEND_BUFFER_SIZE_ERROR: Final = cef_errorcode_t.ERR_SOCKET_SET_SEND_BUFFER_SIZE_ERROR
ERR_SOCKET_RECEIVE_BUFFER_SIZE_UNCHANGEABLE: Final = (
    cef_errorcode_t.ERR_SOCKET_RECEIVE_BUFFER_SIZE_UNCHANGEABLE
)
ERR_SOCKET_SEND_BUFFER_SIZE_UNCHANGEABLE: Final = (
    cef_errorcode_t.ERR_SOCKET_SEND_BUFFER_SIZE_UNCHANGEABLE
)
ERR_SSL_CLIENT_AUTH_CERT_BAD_FORMAT: Final = cef_errorcode_t.ERR_SSL_CLIENT_AUTH_CERT_BAD_FORMAT
ERR_ICANN_NAME_COLLISION: Final = cef_errorcode_t.ERR_ICANN_NAME_COLLISION
ERR_SSL_SERVER_CERT_BAD_FORMAT: Final = cef_errorcode_t.ERR_SSL_SERVER_CERT_BAD_FORMAT
ERR_CT_STH_PARSING_FAILED: Final = cef_errorcode_t.ERR_CT_STH_PARSING_FAILED
ERR_CT_STH_INCOMPLETE: Final = cef_errorcode_t.ERR_CT_STH_INCOMPLETE
ERR_UNABLE_TO_REUSE_CONNECTION_FOR_PROXY_AUTH: Final = (
    cef_errorcode_t.ERR_UNABLE_TO_REUSE_CONNECTION_FOR_PROXY_AUTH
)
ERR_CT_CONSISTENCY_PROOF_PARSING_FAILED: Final = (
    cef_errorcode_t.ERR_CT_CONSISTENCY_PROOF_PARSING_FAILED
)
ERR_SSL_OBSOLETE_CIPHER: Final = cef_errorcode_t.ERR_SSL_OBSOLETE_CIPHER
ERR_WS_UPGRADE: Final = cef_errorcode_t.ERR_WS_UPGRADE
ERR_READ_IF_READY_NOT_IMPLEMENTED: Final = cef_errorcode_t.ERR_READ_IF_READY_NOT_IMPLEMENTED
ERR_NO_BUFFER_SPACE: Final = cef_errorcode_t.ERR_NO_BUFFER_SPACE
ERR_SSL_CLIENT_AUTH_NO_COMMON_ALGORITHMS: Final = (
    cef_errorcode_t.ERR_SSL_CLIENT_AUTH_NO_COMMON_ALGORITHMS
)
ERR_EARLY_DATA_REJECTED: Final = cef_errorcode_t.ERR_EARLY_DATA_REJECTED
ERR_WRONG_VERSION_ON_EARLY_DATA: Final = cef_errorcode_t.ERR_WRONG_VERSION_ON_EARLY_DATA
ERR_TLS13_DOWNGRADE_DETECTED: Final = cef_errorcode_t.ERR_TLS13_DOWNGRADE_DETECTED
ERR_SSL_KEY_USAGE_INCOMPATIBLE: Final = cef_errorcode_t.ERR_SSL_KEY_USAGE_INCOMPATIBLE
ERR_INVALID_ECH_CONFIG_LIST: Final = cef_errorcode_t.ERR_INVALID_ECH_CONFIG_LIST
ERR_ECH_NOT_NEGOTIATED: Final = cef_errorcode_t.ERR_ECH_NOT_NEGOTIATED
ERR_ECH_FALLBACK_CERTIFICATE_INVALID: Final = cef_errorcode_t.ERR_ECH_FALLBACK_CERTIFICATE_INVALID
ERR_PROXY_UNABLE_TO_CONNECT_TO_DESTINATION: Final = (
    cef_errorcode_t.ERR_PROXY_UNABLE_TO_CONNECT_TO_DESTINATION
)
ERR_PROXY_DELEGATE_CANCELED_CONNECT_REQUEST: Final = (
    cef_errorcode_t.ERR_PROXY_DELEGATE_CANCELED_CONNECT_REQUEST
)
ERR_PROXY_DELEGATE_CANCELED_CONNECT_RESPONSE: Final = (
    cef_errorcode_t.ERR_PROXY_DELEGATE_CANCELED_CONNECT_RESPONSE
)
ERR_CERT_COMMON_NAME_INVALID: Final = cef_errorcode_t.ERR_CERT_COMMON_NAME_INVALID
ERR_CERT_DATE_INVALID: Final = cef_errorcode_t.ERR_CERT_DATE_INVALID
ERR_CERT_AUTHORITY_INVALID: Final = cef_errorcode_t.ERR_CERT_AUTHORITY_INVALID
ERR_CERT_CONTAINS_ERRORS: Final = cef_errorcode_t.ERR_CERT_CONTAINS_ERRORS
ERR_CERT_NO_REVOCATION_MECHANISM: Final = cef_errorcode_t.ERR_CERT_NO_REVOCATION_MECHANISM
ERR_CERT_UNABLE_TO_CHECK_REVOCATION: Final = cef_errorcode_t.ERR_CERT_UNABLE_TO_CHECK_REVOCATION
ERR_CERT_REVOKED: Final = cef_errorcode_t.ERR_CERT_REVOKED
ERR_CERT_INVALID: Final = cef_errorcode_t.ERR_CERT_INVALID
ERR_CERT_WEAK_SIGNATURE_ALGORITHM: Final = cef_errorcode_t.ERR_CERT_WEAK_SIGNATURE_ALGORITHM
ERR_CERT_NON_UNIQUE_NAME: Final = cef_errorcode_t.ERR_CERT_NON_UNIQUE_NAME
ERR_CERT_WEAK_KEY: Final = cef_errorcode_t.ERR_CERT_WEAK_KEY
ERR_CERT_NAME_CONSTRAINT_VIOLATION: Final = cef_errorcode_t.ERR_CERT_NAME_CONSTRAINT_VIOLATION
ERR_CERT_VALIDITY_TOO_LONG: Final = cef_errorcode_t.ERR_CERT_VALIDITY_TOO_LONG
ERR_CERTIFICATE_TRANSPARENCY_REQUIRED: Final = cef_errorcode_t.ERR_CERTIFICATE_TRANSPARENCY_REQUIRED
ERR_CERT_KNOWN_INTERCEPTION_BLOCKED: Final = cef_errorcode_t.ERR_CERT_KNOWN_INTERCEPTION_BLOCKED
ERR_CERT_SELF_SIGNED_LOCAL_NETWORK: Final = cef_errorcode_t.ERR_CERT_SELF_SIGNED_LOCAL_NETWORK
ERR_CERT_END: Final = cef_errorcode_t.ERR_CERT_END
ERR_INVALID_URL: Final = cef_errorcode_t.ERR_INVALID_URL
ERR_DISALLOWED_URL_SCHEME: Final = cef_errorcode_t.ERR_DISALLOWED_URL_SCHEME
ERR_UNKNOWN_URL_SCHEME: Final = cef_errorcode_t.ERR_UNKNOWN_URL_SCHEME
ERR_INVALID_REDIRECT: Final = cef_errorcode_t.ERR_INVALID_REDIRECT
ERR_TOO_MANY_REDIRECTS: Final = cef_errorcode_t.ERR_TOO_MANY_REDIRECTS
ERR_UNSAFE_REDIRECT: Final = cef_errorcode_t.ERR_UNSAFE_REDIRECT
ERR_UNSAFE_PORT: Final = cef_errorcode_t.ERR_UNSAFE_PORT
ERR_INVALID_RESPONSE: Final = cef_errorcode_t.ERR_INVALID_RESPONSE
ERR_INVALID_CHUNKED_ENCODING: Final = cef_errorcode_t.ERR_INVALID_CHUNKED_ENCODING
ERR_METHOD_NOT_SUPPORTED: Final = cef_errorcode_t.ERR_METHOD_NOT_SUPPORTED
ERR_UNEXPECTED_PROXY_AUTH: Final = cef_errorcode_t.ERR_UNEXPECTED_PROXY_AUTH
ERR_EMPTY_RESPONSE: Final = cef_errorcode_t.ERR_EMPTY_RESPONSE
ERR_RESPONSE_HEADERS_TOO_BIG: Final = cef_errorcode_t.ERR_RESPONSE_HEADERS_TOO_BIG
ERR_PAC_SCRIPT_FAILED: Final = cef_errorcode_t.ERR_PAC_SCRIPT_FAILED
ERR_REQUEST_RANGE_NOT_SATISFIABLE: Final = cef_errorcode_t.ERR_REQUEST_RANGE_NOT_SATISFIABLE
ERR_MALFORMED_IDENTITY: Final = cef_errorcode_t.ERR_MALFORMED_IDENTITY
ERR_CONTENT_DECODING_FAILED: Final = cef_errorcode_t.ERR_CONTENT_DECODING_FAILED
ERR_NETWORK_IO_SUSPENDED: Final = cef_errorcode_t.ERR_NETWORK_IO_SUSPENDED
ERR_NO_SUPPORTED_PROXIES: Final = cef_errorcode_t.ERR_NO_SUPPORTED_PROXIES
ERR_HTTP2_PROTOCOL_ERROR: Final = cef_errorcode_t.ERR_HTTP2_PROTOCOL_ERROR
ERR_INVALID_AUTH_CREDENTIALS: Final = cef_errorcode_t.ERR_INVALID_AUTH_CREDENTIALS
ERR_UNSUPPORTED_AUTH_SCHEME: Final = cef_errorcode_t.ERR_UNSUPPORTED_AUTH_SCHEME
ERR_ENCODING_DETECTION_FAILED: Final = cef_errorcode_t.ERR_ENCODING_DETECTION_FAILED
ERR_MISSING_AUTH_CREDENTIALS: Final = cef_errorcode_t.ERR_MISSING_AUTH_CREDENTIALS
ERR_UNEXPECTED_SECURITY_LIBRARY_STATUS: Final = (
    cef_errorcode_t.ERR_UNEXPECTED_SECURITY_LIBRARY_STATUS
)
ERR_MISCONFIGURED_AUTH_ENVIRONMENT: Final = cef_errorcode_t.ERR_MISCONFIGURED_AUTH_ENVIRONMENT
ERR_UNDOCUMENTED_SECURITY_LIBRARY_STATUS: Final = (
    cef_errorcode_t.ERR_UNDOCUMENTED_SECURITY_LIBRARY_STATUS
)
ERR_RESPONSE_BODY_TOO_BIG_TO_DRAIN: Final = cef_errorcode_t.ERR_RESPONSE_BODY_TOO_BIG_TO_DRAIN
ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_LENGTH: Final = (
    cef_errorcode_t.ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_LENGTH
)
ERR_INCOMPLETE_HTTP2_HEADERS: Final = cef_errorcode_t.ERR_INCOMPLETE_HTTP2_HEADERS
ERR_PAC_NOT_IN_DHCP: Final = cef_errorcode_t.ERR_PAC_NOT_IN_DHCP
ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_DISPOSITION: Final = (
    cef_errorcode_t.ERR_RESPONSE_HEADERS_MULTIPLE_CONTENT_DISPOSITION
)
ERR_RESPONSE_HEADERS_MULTIPLE_LOCATION: Final = (
    cef_errorcode_t.ERR_RESPONSE_HEADERS_MULTIPLE_LOCATION
)
ERR_HTTP2_SERVER_REFUSED_STREAM: Final = cef_errorcode_t.ERR_HTTP2_SERVER_REFUSED_STREAM
ERR_HTTP2_PING_FAILED: Final = cef_errorcode_t.ERR_HTTP2_PING_FAILED
ERR_CONTENT_LENGTH_MISMATCH: Final = cef_errorcode_t.ERR_CONTENT_LENGTH_MISMATCH
ERR_INCOMPLETE_CHUNKED_ENCODING: Final = cef_errorcode_t.ERR_INCOMPLETE_CHUNKED_ENCODING
ERR_QUIC_PROTOCOL_ERROR: Final = cef_errorcode_t.ERR_QUIC_PROTOCOL_ERROR
ERR_RESPONSE_HEADERS_TRUNCATED: Final = cef_errorcode_t.ERR_RESPONSE_HEADERS_TRUNCATED
ERR_QUIC_HANDSHAKE_FAILED: Final = cef_errorcode_t.ERR_QUIC_HANDSHAKE_FAILED
ERR_HTTP2_INADEQUATE_TRANSPORT_SECURITY: Final = (
    cef_errorcode_t.ERR_HTTP2_INADEQUATE_TRANSPORT_SECURITY
)
ERR_HTTP2_FLOW_CONTROL_ERROR: Final = cef_errorcode_t.ERR_HTTP2_FLOW_CONTROL_ERROR
ERR_HTTP2_FRAME_SIZE_ERROR: Final = cef_errorcode_t.ERR_HTTP2_FRAME_SIZE_ERROR
ERR_HTTP2_COMPRESSION_ERROR: Final = cef_errorcode_t.ERR_HTTP2_COMPRESSION_ERROR
ERR_PROXY_AUTH_REQUESTED_WITH_NO_CONNECTION: Final = (
    cef_errorcode_t.ERR_PROXY_AUTH_REQUESTED_WITH_NO_CONNECTION
)
ERR_HTTP_1_1_REQUIRED: Final = cef_errorcode_t.ERR_HTTP_1_1_REQUIRED
ERR_PROXY_HTTP_1_1_REQUIRED: Final = cef_errorcode_t.ERR_PROXY_HTTP_1_1_REQUIRED
ERR_PAC_SCRIPT_TERMINATED: Final = cef_errorcode_t.ERR_PAC_SCRIPT_TERMINATED
ERR_INVALID_HTTP_RESPONSE: Final = cef_errorcode_t.ERR_INVALID_HTTP_RESPONSE
ERR_CONTENT_DECODING_INIT_FAILED: Final = cef_errorcode_t.ERR_CONTENT_DECODING_INIT_FAILED
ERR_HTTP2_RST_STREAM_NO_ERROR_RECEIVED: Final = (
    cef_errorcode_t.ERR_HTTP2_RST_STREAM_NO_ERROR_RECEIVED
)
ERR_TOO_MANY_RETRIES: Final = cef_errorcode_t.ERR_TOO_MANY_RETRIES
ERR_HTTP2_STREAM_CLOSED: Final = cef_errorcode_t.ERR_HTTP2_STREAM_CLOSED
ERR_HTTP_RESPONSE_CODE_FAILURE: Final = cef_errorcode_t.ERR_HTTP_RESPONSE_CODE_FAILURE
ERR_QUIC_CERT_ROOT_NOT_KNOWN: Final = cef_errorcode_t.ERR_QUIC_CERT_ROOT_NOT_KNOWN
ERR_QUIC_GOAWAY_REQUEST_CAN_BE_RETRIED: Final = (
    cef_errorcode_t.ERR_QUIC_GOAWAY_REQUEST_CAN_BE_RETRIED
)
ERR_TOO_MANY_ACCEPT_CH_RESTARTS: Final = cef_errorcode_t.ERR_TOO_MANY_ACCEPT_CH_RESTARTS
ERR_INCONSISTENT_IP_ADDRESS_SPACE: Final = cef_errorcode_t.ERR_INCONSISTENT_IP_ADDRESS_SPACE
ERR_CACHED_IP_ADDRESS_SPACE_BLOCKED_BY_LOCAL_NETWORK_ACCESS_POLICY: Final = (
    cef_errorcode_t.ERR_CACHED_IP_ADDRESS_SPACE_BLOCKED_BY_LOCAL_NETWORK_ACCESS_POLICY
)
ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS: Final = (
    cef_errorcode_t.ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS
)
ERR_ZSTD_WINDOW_SIZE_TOO_BIG: Final = cef_errorcode_t.ERR_ZSTD_WINDOW_SIZE_TOO_BIG
ERR_DICTIONARY_LOAD_FAILED: Final = cef_errorcode_t.ERR_DICTIONARY_LOAD_FAILED
ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER: Final = (
    cef_errorcode_t.ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER
)
ERR_CACHE_MISS: Final = cef_errorcode_t.ERR_CACHE_MISS
ERR_CACHE_READ_FAILURE: Final = cef_errorcode_t.ERR_CACHE_READ_FAILURE
ERR_CACHE_WRITE_FAILURE: Final = cef_errorcode_t.ERR_CACHE_WRITE_FAILURE
ERR_CACHE_OPERATION_NOT_SUPPORTED: Final = cef_errorcode_t.ERR_CACHE_OPERATION_NOT_SUPPORTED
ERR_CACHE_OPEN_FAILURE: Final = cef_errorcode_t.ERR_CACHE_OPEN_FAILURE
ERR_CACHE_CREATE_FAILURE: Final = cef_errorcode_t.ERR_CACHE_CREATE_FAILURE
ERR_CACHE_RACE: Final = cef_errorcode_t.ERR_CACHE_RACE
ERR_CACHE_CHECKSUM_READ_FAILURE: Final = cef_errorcode_t.ERR_CACHE_CHECKSUM_READ_FAILURE
ERR_CACHE_CHECKSUM_MISMATCH: Final = cef_errorcode_t.ERR_CACHE_CHECKSUM_MISMATCH
ERR_CACHE_LOCK_TIMEOUT: Final = cef_errorcode_t.ERR_CACHE_LOCK_TIMEOUT
ERR_CACHE_AUTH_FAILURE_AFTER_READ: Final = cef_errorcode_t.ERR_CACHE_AUTH_FAILURE_AFTER_READ
ERR_CACHE_ENTRY_NOT_SUITABLE: Final = cef_errorcode_t.ERR_CACHE_ENTRY_NOT_SUITABLE
ERR_CACHE_DOOM_FAILURE: Final = cef_errorcode_t.ERR_CACHE_DOOM_FAILURE
ERR_CACHE_OPEN_OR_CREATE_FAILURE: Final = cef_errorcode_t.ERR_CACHE_OPEN_OR_CREATE_FAILURE
ERR_CACHE_COMPRESSION_FAILURE: Final = cef_errorcode_t.ERR_CACHE_COMPRESSION_FAILURE
ERR_INSECURE_RESPONSE: Final = cef_errorcode_t.ERR_INSECURE_RESPONSE
ERR_NO_PRIVATE_KEY_FOR_CERT: Final = cef_errorcode_t.ERR_NO_PRIVATE_KEY_FOR_CERT
ERR_ADD_USER_CERT_FAILED: Final = cef_errorcode_t.ERR_ADD_USER_CERT_FAILED
ERR_INVALID_SIGNED_EXCHANGE: Final = cef_errorcode_t.ERR_INVALID_SIGNED_EXCHANGE
ERR_INVALID_WEB_BUNDLE: Final = cef_errorcode_t.ERR_INVALID_WEB_BUNDLE
ERR_TRUST_TOKEN_OPERATION_FAILED: Final = cef_errorcode_t.ERR_TRUST_TOKEN_OPERATION_FAILED
ERR_TRUST_TOKEN_OPERATION_SUCCESS_WITHOUT_SENDING_REQUEST: Final = (
    cef_errorcode_t.ERR_TRUST_TOKEN_OPERATION_SUCCESS_WITHOUT_SENDING_REQUEST
)
ERR_HTTPENGINE_PROVIDER_IN_USE: Final = cef_errorcode_t.ERR_HTTPENGINE_PROVIDER_IN_USE
ERR_PKCS12_IMPORT_BAD_PASSWORD: Final = cef_errorcode_t.ERR_PKCS12_IMPORT_BAD_PASSWORD
ERR_PKCS12_IMPORT_FAILED: Final = cef_errorcode_t.ERR_PKCS12_IMPORT_FAILED
ERR_IMPORT_CA_CERT_NOT_CA: Final = cef_errorcode_t.ERR_IMPORT_CA_CERT_NOT_CA
ERR_IMPORT_CERT_ALREADY_EXISTS: Final = cef_errorcode_t.ERR_IMPORT_CERT_ALREADY_EXISTS
ERR_IMPORT_CA_CERT_FAILED: Final = cef_errorcode_t.ERR_IMPORT_CA_CERT_FAILED
ERR_IMPORT_SERVER_CERT_FAILED: Final = cef_errorcode_t.ERR_IMPORT_SERVER_CERT_FAILED
ERR_PKCS12_IMPORT_INVALID_MAC: Final = cef_errorcode_t.ERR_PKCS12_IMPORT_INVALID_MAC
ERR_PKCS12_IMPORT_INVALID_FILE: Final = cef_errorcode_t.ERR_PKCS12_IMPORT_INVALID_FILE
ERR_PKCS12_IMPORT_UNSUPPORTED: Final = cef_errorcode_t.ERR_PKCS12_IMPORT_UNSUPPORTED
ERR_KEY_GENERATION_FAILED: Final = cef_errorcode_t.ERR_KEY_GENERATION_FAILED
ERR_PRIVATE_KEY_EXPORT_FAILED: Final = cef_errorcode_t.ERR_PRIVATE_KEY_EXPORT_FAILED
ERR_SELF_SIGNED_CERT_GENERATION_FAILED: Final = (
    cef_errorcode_t.ERR_SELF_SIGNED_CERT_GENERATION_FAILED
)
ERR_CERT_DATABASE_CHANGED: Final = cef_errorcode_t.ERR_CERT_DATABASE_CHANGED
ERR_CERT_VERIFIER_CHANGED: Final = cef_errorcode_t.ERR_CERT_VERIFIER_CHANGED
ERR_DNS_MALFORMED_RESPONSE: Final = cef_errorcode_t.ERR_DNS_MALFORMED_RESPONSE
ERR_DNS_SERVER_REQUIRES_TCP: Final = cef_errorcode_t.ERR_DNS_SERVER_REQUIRES_TCP
ERR_DNS_TIMED_OUT: Final = cef_errorcode_t.ERR_DNS_TIMED_OUT
ERR_DNS_CACHE_MISS: Final = cef_errorcode_t.ERR_DNS_CACHE_MISS
ERR_DNS_SEARCH_EMPTY: Final = cef_errorcode_t.ERR_DNS_SEARCH_EMPTY
ERR_DNS_SORT_ERROR: Final = cef_errorcode_t.ERR_DNS_SORT_ERROR
ERR_DNS_SECURE_RESOLVER_HOSTNAME_RESOLUTION_FAILED: Final = (
    cef_errorcode_t.ERR_DNS_SECURE_RESOLVER_HOSTNAME_RESOLUTION_FAILED
)
ERR_DNS_NAME_HTTPS_ONLY: Final = cef_errorcode_t.ERR_DNS_NAME_HTTPS_ONLY
ERR_DNS_REQUEST_CANCELLED: Final = cef_errorcode_t.ERR_DNS_REQUEST_CANCELLED
ERR_DNS_NO_MATCHING_SUPPORTED_ALPN: Final = cef_errorcode_t.ERR_DNS_NO_MATCHING_SUPPORTED_ALPN
ERR_DNS_SECURE_PROBE_RECORD_INVALID: Final = cef_errorcode_t.ERR_DNS_SECURE_PROBE_RECORD_INVALID
ERR_DNS_CACHE_INVALIDATION_IN_PROGRESS: Final = (
    cef_errorcode_t.ERR_DNS_CACHE_INVALIDATION_IN_PROGRESS
)
ERR_DNS_FORMAT_ERROR: Final = cef_errorcode_t.ERR_DNS_FORMAT_ERROR
ERR_DNS_SERVER_FAILURE: Final = cef_errorcode_t.ERR_DNS_SERVER_FAILURE
ERR_DNS_NOT_IMPLEMENTED: Final = cef_errorcode_t.ERR_DNS_NOT_IMPLEMENTED
ERR_DNS_REFUSED: Final = cef_errorcode_t.ERR_DNS_REFUSED
ERR_DNS_OTHER_FAILURE: Final = cef_errorcode_t.ERR_DNS_OTHER_FAILURE
ERR_BLOB_INVALID_CONSTRUCTION_ARGUMENTS: Final = (
    cef_errorcode_t.ERR_BLOB_INVALID_CONSTRUCTION_ARGUMENTS
)
ERR_BLOB_OUT_OF_MEMORY: Final = cef_errorcode_t.ERR_BLOB_OUT_OF_MEMORY
ERR_BLOB_FILE_WRITE_FAILED: Final = cef_errorcode_t.ERR_BLOB_FILE_WRITE_FAILED
ERR_BLOB_SOURCE_DIED_IN_TRANSIT: Final = cef_errorcode_t.ERR_BLOB_SOURCE_DIED_IN_TRANSIT
ERR_BLOB_DEREFERENCED_WHILE_BUILDING: Final = cef_errorcode_t.ERR_BLOB_DEREFERENCED_WHILE_BUILDING
ERR_BLOB_REFERENCED_BLOB_BROKEN: Final = cef_errorcode_t.ERR_BLOB_REFERENCED_BLOB_BROKEN
ERR_BLOB_REFERENCED_FILE_UNAVAILABLE: Final = cef_errorcode_t.ERR_BLOB_REFERENCED_FILE_UNAVAILABLE

class cef_transition_type_t(enum.IntFlag):
    """
    Transition type for a request. Made up of one source value and 0 or more
    qualifiers.
    """

    TT_LINK = 0
    """
    Source is a link click or the JavaScript window.open function. This is
    also the default value for requests like sub-resource loads that are not
    navigations.
    """

    TT_EXPLICIT = 1
    """
    Source is some other "explicit" navigation. This is the default value for
    navigations where the actual type is unknown. See also
    TT_DIRECT_LOAD_FLAG.
    """

    TT_AUTO_BOOKMARK = 2
    """
    User got to this page through a suggestion in the UI (for example, via the
    destinations page). Chrome style only.
    """

    TT_AUTO_SUBFRAME = 3
    """
    Source is a subframe navigation. This is any content that is automatically
    loaded in a non-toplevel frame. For example, if a page consists of several
    frames containing ads, those ad URLs will have this transition type.
    The user may not even realize the content in these pages is a separate
    frame, so may not care about the URL.
    """

    TT_MANUAL_SUBFRAME = 4
    """
    Source is a subframe navigation explicitly requested by the user that will
    generate new navigation entries in the back/forward list. These are
    probably more important than frames that were automatically loaded in
    the background because the user probably cares about the fact that this
    link was loaded.
    """

    TT_GENERATED = 5
    """
    User got to this page by typing in the URL bar and selecting an entry
    that did not look like a URL.  For example, a match might have the URL
    of a Google search result page, but appear like "Search Google for ...".
    These are not quite the same as EXPLICIT navigations because the user
    didn't type or see the destination URL. Chrome style only.
    See also TT_KEYWORD.
    """

    TT_AUTO_TOPLEVEL = 6
    """
    This is a toplevel navigation. This is any content that is automatically
    loaded in a toplevel frame.  For example, opening a tab to show the ASH
    screen saver, opening the devtools window, opening the NTP after the safe
    browsing warning, opening web-based dialog boxes are examples of
    AUTO_TOPLEVEL navigations. Chrome style only.
    """

    TT_FORM_SUBMIT = 7
    """
    Source is a form submission by the user. NOTE: In some situations
    submitting a form does not result in this transition type. This can happen
    if the form uses a script to submit the contents.
    """

    TT_RELOAD = 8
    """
    Source is a "reload" of the page via the Reload function or by re-visiting
    the same URL. NOTE: This is distinct from the concept of whether a
    particular load uses "reload semantics" (i.e. bypasses cached data).
    """

    TT_KEYWORD = 9
    """
    The url was generated from a replaceable keyword other than the default
    search provider. If the user types a keyword (which also applies to
    tab-to-search) in the omnibox this qualifier is applied to the transition
    type of the generated url. TemplateURLModel then may generate an
    additional visit with a transition type of TT_KEYWORD_GENERATED against
    the url 'http://' + keyword. For example, if you do a tab-to-search
    against wikipedia the generated url has a transition qualifer of
    TT_KEYWORD, and TemplateURLModel generates a visit for 'wikipedia.org'
    with a transition type of TT_KEYWORD_GENERATED. Chrome style only.
    """

    TT_KEYWORD_GENERATED = 10
    """
    Corresponds to a visit generated for a keyword. See description of
    TT_KEYWORD for more details. Chrome style only.
    """

    TT_NUM_VALUES = 11

    TT_SOURCE_MASK = 255
    """
    General mask defining the bits used for the source values.
    """

    TT_BLOCKED_FLAG = 0x800000
    """
    Attempted to visit a URL but was blocked.
    """

    TT_FORWARD_BACK_FLAG = 0x1000000
    """
    Used the Forward or Back function to navigate among browsing history.
    Will be ORed to the transition type for the original load.
    """

    TT_DIRECT_LOAD_FLAG = 0x2000000
    """
    Loaded a URL directly via CreateBrowser, LoadURL or LoadRequest.
    """

    TT_HOME_PAGE_FLAG = 0x4000000
    """
    User is navigating to the home page. Chrome style only.
    """

    TT_FROM_API_FLAG = 0x8000000
    """
    The transition originated from an external application; the exact
    definition of this is embedder dependent. Chrome style only.
    """

    TT_CHAIN_START_FLAG = 0x10000000
    """
    The beginning of a navigation chain.
    """

    TT_CHAIN_END_FLAG = 0x20000000
    """
    The last transition in a redirect chain.
    """

    TT_CLIENT_REDIRECT_FLAG = 0x40000000
    """
    Redirects caused by JavaScript or a meta refresh tag on the page.
    """

    TT_SERVER_REDIRECT_FLAG = 0x80000000
    """
    Redirects sent from the server by HTTP headers.
    """

    TT_IS_REDIRECT_MASK = 0xC0000000
    """
    Used to test whether a transition involves a redirect.
    """

    TT_QUALIFIER_MASK = 0xFFFFFF00
    """
    General mask defining the bits used for the qualifiers.
    """

TT_LINK: Final = cef_transition_type_t.TT_LINK
TT_EXPLICIT: Final = cef_transition_type_t.TT_EXPLICIT
TT_AUTO_BOOKMARK: Final = cef_transition_type_t.TT_AUTO_BOOKMARK
TT_AUTO_SUBFRAME: Final = cef_transition_type_t.TT_AUTO_SUBFRAME
TT_MANUAL_SUBFRAME: Final = cef_transition_type_t.TT_MANUAL_SUBFRAME
TT_GENERATED: Final = cef_transition_type_t.TT_GENERATED
TT_AUTO_TOPLEVEL: Final = cef_transition_type_t.TT_AUTO_TOPLEVEL
TT_FORM_SUBMIT: Final = cef_transition_type_t.TT_FORM_SUBMIT
TT_RELOAD: Final = cef_transition_type_t.TT_RELOAD
TT_KEYWORD: Final = cef_transition_type_t.TT_KEYWORD
TT_KEYWORD_GENERATED: Final = cef_transition_type_t.TT_KEYWORD_GENERATED
TT_NUM_VALUES: Final = cef_transition_type_t.TT_NUM_VALUES
TT_SOURCE_MASK: Final = cef_transition_type_t.TT_SOURCE_MASK
TT_BLOCKED_FLAG: Final = cef_transition_type_t.TT_BLOCKED_FLAG
TT_FORWARD_BACK_FLAG: Final = cef_transition_type_t.TT_FORWARD_BACK_FLAG
TT_DIRECT_LOAD_FLAG: Final = cef_transition_type_t.TT_DIRECT_LOAD_FLAG
TT_HOME_PAGE_FLAG: Final = cef_transition_type_t.TT_HOME_PAGE_FLAG
TT_FROM_API_FLAG: Final = cef_transition_type_t.TT_FROM_API_FLAG
TT_CHAIN_START_FLAG: Final = cef_transition_type_t.TT_CHAIN_START_FLAG
TT_CHAIN_END_FLAG: Final = cef_transition_type_t.TT_CHAIN_END_FLAG
TT_CLIENT_REDIRECT_FLAG: Final = cef_transition_type_t.TT_CLIENT_REDIRECT_FLAG
TT_SERVER_REDIRECT_FLAG: Final = cef_transition_type_t.TT_SERVER_REDIRECT_FLAG
TT_IS_REDIRECT_MASK: Final = cef_transition_type_t.TT_IS_REDIRECT_MASK
TT_QUALIFIER_MASK: Final = cef_transition_type_t.TT_QUALIFIER_MASK

class cef_uri_unescape_rule_t(enum.IntFlag):
    """
    URI unescape rules passed to CefURIDecode().
    """

    UU_NONE = 0
    """
    Don't unescape anything at all.
    """

    UU_NORMAL = 1
    """
    Don't unescape anything special, but all normal unescaping will happen.
    This is a placeholder and can't be combined with other flags (since it's
    just the absence of them). All other unescape rules imply "normal" in
    addition to their special meaning. Things like escaped letters, digits,
    and most symbols will get unescaped with this mode.
    """

    UU_SPACES = 2
    """
    Convert %20 to spaces. In some places where we're showing URLs, we may
    want this. In places where the URL may be copied and pasted out, then
    you wouldn't want this since it might not be interpreted in one piece
    by other applications.
    """

    UU_PATH_SEPARATORS = 4
    """
    Unescapes '/' and '\\\\'. If these characters were unescaped, the resulting
    URL won't be the same as the source one. Moreover, they are dangerous to
    unescape in strings that will be used as file paths or names. This value
    should only be used when slashes don't have special meaning, like data
    URLs.
    """

    UU_URL_SPECIAL_CHARS_EXCEPT_PATH_SEPARATORS = 8
    """
    Unescapes various characters that will change the meaning of URLs,
    including '%', '+', '&', '#'. Does not unescape path separators.
    If these characters were unescaped, the resulting URL won't be the same
    as the source one. This flag is used when generating final output like
    filenames for URLs where we won't be interpreting as a URL and want to do
    as much unescaping as possible.
    """

    UU_REPLACE_PLUS_WITH_SPACE = 16
    """
    URL queries use "+" for space. This flag controls that replacement.
    """

UU_NONE: Final = cef_uri_unescape_rule_t.UU_NONE
UU_NORMAL: Final = cef_uri_unescape_rule_t.UU_NORMAL
UU_SPACES: Final = cef_uri_unescape_rule_t.UU_SPACES
UU_PATH_SEPARATORS: Final = cef_uri_unescape_rule_t.UU_PATH_SEPARATORS
UU_URL_SPECIAL_CHARS_EXCEPT_PATH_SEPARATORS: Final = (
    cef_uri_unescape_rule_t.UU_URL_SPECIAL_CHARS_EXCEPT_PATH_SEPARATORS
)
UU_REPLACE_PLUS_WITH_SPACE: Final = cef_uri_unescape_rule_t.UU_REPLACE_PLUS_WITH_SPACE

class cef_thread_id_t(enum.IntEnum):
    """
    Existing thread IDs.
    """

    TID_UI = 0
    """
    The main thread in the browser. This will be the same as the main
    application thread if CefInitialize() is called with a
    CefSettings.multi_threaded_message_loop value of false. Do not perform
    blocking tasks on this thread. All tasks posted after
    CefBrowserProcessHandler::OnContextInitialized() and before CefShutdown()
    are guaranteed to run. This thread will outlive all other CEF threads.
    """

    TID_FILE_BACKGROUND = 1
    """
    Used for blocking tasks like file system access where the user won't
    notice if the task takes an arbitrarily long time to complete. All tasks
    posted after CefBrowserProcessHandler::OnContextInitialized() and before
    CefShutdown() are guaranteed to run.
    """

    TID_FILE_USER_VISIBLE = 2
    """
    Used for blocking tasks like file system access that affect UI or
    responsiveness of future user interactions. Do not use if an immediate
    response to a user interaction is expected. All tasks posted after
    CefBrowserProcessHandler::OnContextInitialized() and before CefShutdown()
    are guaranteed to run.
    Examples:
    - Updating the UI to reflect progress on a long task.
    - Loading data that might be shown in the UI after a future user
      interaction.
    """

    TID_FILE_USER_BLOCKING = 3
    """
    Used for blocking tasks like file system access that affect UI
    immediately after a user interaction. All tasks posted after
    CefBrowserProcessHandler::OnContextInitialized() and before CefShutdown()
    are guaranteed to run.
    Example: Generating data shown in the UI immediately after a click.
    """

    TID_PROCESS_LAUNCHER = 4
    """
    Used to launch and terminate browser processes.
    """

    TID_IO = 5
    """
    Used to process IPC and network messages. Do not perform blocking tasks on
    this thread. All tasks posted after
    CefBrowserProcessHandler::OnContextInitialized() and before CefShutdown()
    are guaranteed to run.
    """

    TID_RENDERER = 6
    """
    The main thread in the renderer. Used for all WebKit and V8 interaction.
    Tasks may be posted to this thread after
    CefRenderProcessHandler::OnWebKitInitialized but are not guaranteed to
    run before sub-process termination (sub-processes may be killed at any
    time without warning).
    """

    TID_NUM_VALUES = 7

TID_UI: Final = cef_thread_id_t.TID_UI
TID_FILE_BACKGROUND: Final = cef_thread_id_t.TID_FILE_BACKGROUND
TID_FILE_USER_VISIBLE: Final = cef_thread_id_t.TID_FILE_USER_VISIBLE
TID_FILE_USER_BLOCKING: Final = cef_thread_id_t.TID_FILE_USER_BLOCKING
TID_PROCESS_LAUNCHER: Final = cef_thread_id_t.TID_PROCESS_LAUNCHER
TID_IO: Final = cef_thread_id_t.TID_IO
TID_RENDERER: Final = cef_thread_id_t.TID_RENDERER
TID_NUM_VALUES: Final = cef_thread_id_t.TID_NUM_VALUES

class cef_chrome_toolbar_type_t(enum.IntEnum):
    """
    Chrome toolbar types.
    """

    CEF_CTT_UNKNOWN = 0

    CEF_CTT_NONE = 1

    CEF_CTT_NORMAL = 2

    CEF_CTT_LOCATION = 3

    CEF_CTT_NUM_VALUES = 4

CEF_CTT_UNKNOWN: Final = cef_chrome_toolbar_type_t.CEF_CTT_UNKNOWN
CEF_CTT_NONE: Final = cef_chrome_toolbar_type_t.CEF_CTT_NONE
CEF_CTT_NORMAL: Final = cef_chrome_toolbar_type_t.CEF_CTT_NORMAL
CEF_CTT_LOCATION: Final = cef_chrome_toolbar_type_t.CEF_CTT_LOCATION
CEF_CTT_NUM_VALUES: Final = cef_chrome_toolbar_type_t.CEF_CTT_NUM_VALUES

class cef_show_state_t(enum.IntEnum):
    """
    Show states supported by CefWindowDelegate::GetInitialShowState.
    """

    CEF_SHOW_STATE_NORMAL = 0
    """
    Show the window as normal.
    """

    CEF_SHOW_STATE_MINIMIZED = 1
    """
    Show the window as minimized.
    """

    CEF_SHOW_STATE_MAXIMIZED = 2
    """
    Show the window as maximized.
    """

    CEF_SHOW_STATE_FULLSCREEN = 3
    """
    Show the window as fullscreen.
    """

    CEF_SHOW_STATE_HIDDEN = 4
    """
    Show the window as hidden (no dock thumbnail).
    Only supported on MacOS.
    """

    CEF_SHOW_STATE_NUM_VALUES = 5

CEF_SHOW_STATE_NORMAL: Final = cef_show_state_t.CEF_SHOW_STATE_NORMAL
CEF_SHOW_STATE_MINIMIZED: Final = cef_show_state_t.CEF_SHOW_STATE_MINIMIZED
CEF_SHOW_STATE_MAXIMIZED: Final = cef_show_state_t.CEF_SHOW_STATE_MAXIMIZED
CEF_SHOW_STATE_FULLSCREEN: Final = cef_show_state_t.CEF_SHOW_STATE_FULLSCREEN
CEF_SHOW_STATE_HIDDEN: Final = cef_show_state_t.CEF_SHOW_STATE_HIDDEN
CEF_SHOW_STATE_NUM_VALUES: Final = cef_show_state_t.CEF_SHOW_STATE_NUM_VALUES

class cef_gesture_command_t(enum.IntEnum):
    """
    Specifies the gesture commands.
    """

    CEF_GESTURE_COMMAND_BACK = 0

    CEF_GESTURE_COMMAND_FORWARD = 1

CEF_GESTURE_COMMAND_BACK: Final = cef_gesture_command_t.CEF_GESTURE_COMMAND_BACK
CEF_GESTURE_COMMAND_FORWARD: Final = cef_gesture_command_t.CEF_GESTURE_COMMAND_FORWARD

class cef_scheme_options_t(enum.IntFlag):
    """
    Configuration options for registering a custom scheme.
    These values are used when calling AddCustomScheme.
    """

    CEF_SCHEME_OPTION_NONE = 0

    CEF_SCHEME_OPTION_STANDARD = 1
    """
    If CEF_SCHEME_OPTION_STANDARD is set the scheme will be treated as a
    standard scheme. Standard schemes are subject to URL canonicalization and
    parsing rules as defined in the Common Internet Scheme Syntax RFC 1738
    Section 3.1 available at http://www.ietf.org/rfc/rfc1738.txt

    In particular, the syntax for standard scheme URLs must be of the form:
    <pre>
     [scheme]://[username]:[password]@[host]:[port]/[url-path]
    </pre> Standard scheme URLs must have a host component that is a fully
    qualified domain name as defined in Section 3.5 of RFC 1034 [13] and
    Section 2.1 of RFC 1123. These URLs will be canonicalized to
    "scheme://host/path" in the simplest case and
    "scheme://username:password@host:port/path" in the most explicit case. For
    example, "scheme:host/path" and "scheme:///host/path" will both be
    canonicalized to "scheme://host/path". The origin of a standard scheme URL
    is the combination of scheme, host and port (i.e., "scheme://host:port" in
    the most explicit case).

    For non-standard scheme URLs only the "scheme:" component is parsed and
    canonicalized. The remainder of the URL will be passed to the handler as-
    is. For example, "scheme:///some%20text" will remain the same.
    Non-standard scheme URLs cannot be used as a target for form submission.
    """

    CEF_SCHEME_OPTION_LOCAL = 2
    """
    If CEF_SCHEME_OPTION_LOCAL is set the scheme will be treated with the same
    security rules as those applied to "file" URLs. Normal pages cannot link
    to or access local URLs. Also, by default, local URLs can only perform
    XMLHttpRequest calls to the same URL (origin + path) that originated the
    request. To allow XMLHttpRequest calls from a local URL to other URLs with
    the same origin set the CefSettings.file_access_from_file_urls_allowed
    value to true (1). To allow XMLHttpRequest calls from a local URL to all
    origins set the CefSettings.universal_access_from_file_urls_allowed value
    to true (1).
    """

    CEF_SCHEME_OPTION_DISPLAY_ISOLATED = 4
    """
    If CEF_SCHEME_OPTION_DISPLAY_ISOLATED is set the scheme can only be
    displayed from other content hosted with the same scheme. For example,
    pages in other origins cannot create iframes or hyperlinks to URLs with
    the scheme. For schemes that must be accessible from other schemes don't
    set this, set CEF_SCHEME_OPTION_CORS_ENABLED, and use CORS
    "Access-Control-Allow-Origin" headers to further restrict access.
    """

    CEF_SCHEME_OPTION_SECURE = 8
    """
    If CEF_SCHEME_OPTION_SECURE is set the scheme will be treated with the
    same security rules as those applied to "https" URLs. For example, loading
    this scheme from other secure schemes will not trigger mixed content
    warnings.
    """

    CEF_SCHEME_OPTION_CORS_ENABLED = 16
    """
    If CEF_SCHEME_OPTION_CORS_ENABLED is set the scheme can be sent CORS
    requests. This value should be set in most cases where
    CEF_SCHEME_OPTION_STANDARD is set.
    """

    CEF_SCHEME_OPTION_CSP_BYPASSING = 32
    """
    If CEF_SCHEME_OPTION_CSP_BYPASSING is set the scheme can bypass Content-
    Security-Policy (CSP) checks. This value should not be set in most cases
    where CEF_SCHEME_OPTION_STANDARD is set.
    """

    CEF_SCHEME_OPTION_FETCH_ENABLED = 64
    """
    If CEF_SCHEME_OPTION_FETCH_ENABLED is set the scheme can perform Fetch API
    requests.
    """

CEF_SCHEME_OPTION_NONE: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_NONE
CEF_SCHEME_OPTION_STANDARD: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_STANDARD
CEF_SCHEME_OPTION_LOCAL: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_LOCAL
CEF_SCHEME_OPTION_DISPLAY_ISOLATED: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_DISPLAY_ISOLATED
CEF_SCHEME_OPTION_SECURE: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_SECURE
CEF_SCHEME_OPTION_CORS_ENABLED: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_CORS_ENABLED
CEF_SCHEME_OPTION_CSP_BYPASSING: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_CSP_BYPASSING
CEF_SCHEME_OPTION_FETCH_ENABLED: Final = cef_scheme_options_t.CEF_SCHEME_OPTION_FETCH_ENABLED

class cef_referrer_policy_t(enum.IntEnum):
    """
    Policy for how the Referrer HTTP header value will be sent during
    navigation. If the `--no-referrers` command-line flag is specified then the
    policy value will be ignored and the Referrer value will never be sent. Must
    be kept synchronized with net::URLRequest::ReferrerPolicy from Chromium.
    """

    REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE = 0
    """
    Clear the referrer header if the header value is HTTPS but the request
    destination is HTTP. This is the default behavior.
    """

    REFERRER_POLICY_DEFAULT = 0

    REFERRER_POLICY_REDUCE_REFERRER_GRANULARITY_ON_TRANSITION_CROSS_ORIGIN = 1
    """
    A slight variant on CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE:
    If the request destination is HTTP, an HTTPS referrer will be cleared. If
    the request's destination is cross-origin with the referrer (but does not
    downgrade), the referrer's granularity will be stripped down to an origin
    rather than a full URL. Same-origin requests will send the full referrer.
    """

    REFERRER_POLICY_ORIGIN_ONLY_ON_TRANSITION_CROSS_ORIGIN = 2
    """
    Strip the referrer down to an origin when the origin of the referrer is
    different from the destination's origin.
    """

    REFERRER_POLICY_NEVER_CLEAR_REFERRER = 3
    """
    Never change the referrer.
    """

    REFERRER_POLICY_ORIGIN = 4
    """
    Strip the referrer down to the origin regardless of the redirect location.
    """

    REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_CROSS_ORIGIN = 5
    """
    Clear the referrer when the request's referrer is cross-origin with the
    request's destination.
    """

    REFERRER_POLICY_ORIGIN_CLEAR_ON_TRANSITION_FROM_SECURE_TO_INSECURE = 6
    """
    Strip the referrer down to the origin, but clear it entirely if the
    referrer value is HTTPS and the destination is HTTP.
    """

    REFERRER_POLICY_NO_REFERRER = 7
    """
    Always clear the referrer regardless of the request destination.
    """

    REFERRER_POLICY_NUM_VALUES = 8
    """
    Always the last value in this enumeration.
    """

REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE
)
REFERRER_POLICY_DEFAULT: Final = cef_referrer_policy_t.REFERRER_POLICY_DEFAULT
REFERRER_POLICY_REDUCE_REFERRER_GRANULARITY_ON_TRANSITION_CROSS_ORIGIN: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_REDUCE_REFERRER_GRANULARITY_ON_TRANSITION_CROSS_ORIGIN
)
REFERRER_POLICY_ORIGIN_ONLY_ON_TRANSITION_CROSS_ORIGIN: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_ORIGIN_ONLY_ON_TRANSITION_CROSS_ORIGIN
)
REFERRER_POLICY_NEVER_CLEAR_REFERRER: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_NEVER_CLEAR_REFERRER
)
REFERRER_POLICY_ORIGIN: Final = cef_referrer_policy_t.REFERRER_POLICY_ORIGIN
REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_CROSS_ORIGIN: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_CROSS_ORIGIN
)
REFERRER_POLICY_ORIGIN_CLEAR_ON_TRANSITION_FROM_SECURE_TO_INSECURE: Final = (
    cef_referrer_policy_t.REFERRER_POLICY_ORIGIN_CLEAR_ON_TRANSITION_FROM_SECURE_TO_INSECURE
)
REFERRER_POLICY_NO_REFERRER: Final = cef_referrer_policy_t.REFERRER_POLICY_NO_REFERRER
REFERRER_POLICY_NUM_VALUES: Final = cef_referrer_policy_t.REFERRER_POLICY_NUM_VALUES

class cef_urlrequest_flags_t(enum.IntFlag):
    """
    Flags used to customize the behavior of CefURLRequest.
    """

    UR_FLAG_NONE = 0
    """
    Default behavior.
    """

    UR_FLAG_SKIP_CACHE = 1
    """
    If set the cache will be skipped when handling the request. Setting this
    value is equivalent to specifying the "Cache-Control: no-cache" request
    header. Setting this value in combination with UR_FLAG_ONLY_FROM_CACHE
    will cause the request to fail.
    """

    UR_FLAG_ONLY_FROM_CACHE = 2
    """
    If set the request will fail if it cannot be served from the cache (or
    some equivalent local store). Setting this value is equivalent to
    specifying the "Cache-Control: only-if-cached" request header. Setting
    this value in combination with UR_FLAG_SKIP_CACHE or UR_FLAG_DISABLE_CACHE
    will cause the request to fail.
    """

    UR_FLAG_DISABLE_CACHE = 4
    """
    If set the cache will not be used at all. Setting this value is equivalent
    to specifying the "Cache-Control: no-store" request header. Setting this
    value in combination with UR_FLAG_ONLY_FROM_CACHE will cause the request
    to fail.
    """

    UR_FLAG_ALLOW_STORED_CREDENTIALS = 8
    """
    If set user name, password, and cookies may be sent with the request, and
    cookies may be saved from the response.
    """

    UR_FLAG_REPORT_UPLOAD_PROGRESS = 16
    """
    If set upload progress events will be generated when a request has a body.
    """

    UR_FLAG_NO_DOWNLOAD_DATA = 32
    """
    If set the CefURLRequestClient::OnDownloadData method will not be called.
    """

    UR_FLAG_STOP_ON_REDIRECT = 128
    """
    If set 3XX responses will cause the fetch to halt immediately rather than
    continue through the redirect.
    """

UR_FLAG_NONE: Final = cef_urlrequest_flags_t.UR_FLAG_NONE
UR_FLAG_SKIP_CACHE: Final = cef_urlrequest_flags_t.UR_FLAG_SKIP_CACHE
UR_FLAG_ONLY_FROM_CACHE: Final = cef_urlrequest_flags_t.UR_FLAG_ONLY_FROM_CACHE
UR_FLAG_DISABLE_CACHE: Final = cef_urlrequest_flags_t.UR_FLAG_DISABLE_CACHE
UR_FLAG_ALLOW_STORED_CREDENTIALS: Final = cef_urlrequest_flags_t.UR_FLAG_ALLOW_STORED_CREDENTIALS
UR_FLAG_REPORT_UPLOAD_PROGRESS: Final = cef_urlrequest_flags_t.UR_FLAG_REPORT_UPLOAD_PROGRESS
UR_FLAG_NO_DOWNLOAD_DATA: Final = cef_urlrequest_flags_t.UR_FLAG_NO_DOWNLOAD_DATA
UR_FLAG_STOP_ON_REDIRECT: Final = cef_urlrequest_flags_t.UR_FLAG_STOP_ON_REDIRECT

class cef_resource_type_t(enum.IntEnum):
    """
    Resource type for a request. These constants match their equivalents in
    Chromium's ResourceType and should not be renumbered.
    """

    RT_MAIN_FRAME = 0
    """
    Top level page.
    """

    RT_SUB_FRAME = 1
    """
    Frame or iframe.
    """

    RT_STYLESHEET = 2
    """
    CSS stylesheet.
    """

    RT_SCRIPT = 3
    """
    External script.
    """

    RT_IMAGE = 4
    """
    Image (jpg/gif/png/etc).
    """

    RT_FONT_RESOURCE = 5
    """
    Font.
    """

    RT_SUB_RESOURCE = 6
    """
    Some other subresource. This is the default type if the actual type is
    unknown.
    """

    RT_OBJECT = 7
    """
    Object (or embed) tag for a plugin, or a resource that a plugin requested.
    """

    RT_MEDIA = 8
    """
    Media resource.
    """

    RT_WORKER = 9
    """
    Main resource of a dedicated worker.
    """

    RT_SHARED_WORKER = 10
    """
    Main resource of a shared worker.
    """

    RT_PREFETCH = 11
    """
    Explicitly requested prefetch.
    """

    RT_FAVICON = 12
    """
    Favicon.
    """

    RT_XHR = 13
    """
    XMLHttpRequest.
    """

    RT_PING = 14
    """
    A request for a "<ping>".
    """

    RT_SERVICE_WORKER = 15
    """
    Main resource of a service worker.
    """

    RT_CSP_REPORT = 16
    """
    A report of Content Security Policy violations.
    """

    RT_PLUGIN_RESOURCE = 17
    """
    A resource that a plugin requested.
    """

    RT_NAVIGATION_PRELOAD_MAIN_FRAME = 19
    """
    A main-frame service worker navigation preload request.
    """

    RT_NAVIGATION_PRELOAD_SUB_FRAME = 20
    """
    A sub-frame service worker navigation preload request.
    """

    RT_NUM_VALUES = 21

RT_MAIN_FRAME: Final = cef_resource_type_t.RT_MAIN_FRAME
RT_SUB_FRAME: Final = cef_resource_type_t.RT_SUB_FRAME
RT_STYLESHEET: Final = cef_resource_type_t.RT_STYLESHEET
RT_SCRIPT: Final = cef_resource_type_t.RT_SCRIPT
RT_IMAGE: Final = cef_resource_type_t.RT_IMAGE
RT_FONT_RESOURCE: Final = cef_resource_type_t.RT_FONT_RESOURCE
RT_SUB_RESOURCE: Final = cef_resource_type_t.RT_SUB_RESOURCE
RT_OBJECT: Final = cef_resource_type_t.RT_OBJECT
RT_MEDIA: Final = cef_resource_type_t.RT_MEDIA
RT_WORKER: Final = cef_resource_type_t.RT_WORKER
RT_SHARED_WORKER: Final = cef_resource_type_t.RT_SHARED_WORKER
RT_PREFETCH: Final = cef_resource_type_t.RT_PREFETCH
RT_FAVICON: Final = cef_resource_type_t.RT_FAVICON
RT_XHR: Final = cef_resource_type_t.RT_XHR
RT_PING: Final = cef_resource_type_t.RT_PING
RT_SERVICE_WORKER: Final = cef_resource_type_t.RT_SERVICE_WORKER
RT_CSP_REPORT: Final = cef_resource_type_t.RT_CSP_REPORT
RT_PLUGIN_RESOURCE: Final = cef_resource_type_t.RT_PLUGIN_RESOURCE
RT_NAVIGATION_PRELOAD_MAIN_FRAME: Final = cef_resource_type_t.RT_NAVIGATION_PRELOAD_MAIN_FRAME
RT_NAVIGATION_PRELOAD_SUB_FRAME: Final = cef_resource_type_t.RT_NAVIGATION_PRELOAD_SUB_FRAME
RT_NUM_VALUES: Final = cef_resource_type_t.RT_NUM_VALUES

class cef_postdataelement_type_t(enum.IntEnum):
    """
    Post data elements may represent either bytes or files.
    """

    PDE_TYPE_EMPTY = 0

    PDE_TYPE_BYTES = 1

    PDE_TYPE_FILE = 2

    PDE_TYPE_NUM_VALUES = 3

PDE_TYPE_EMPTY: Final = cef_postdataelement_type_t.PDE_TYPE_EMPTY
PDE_TYPE_BYTES: Final = cef_postdataelement_type_t.PDE_TYPE_BYTES
PDE_TYPE_FILE: Final = cef_postdataelement_type_t.PDE_TYPE_FILE
PDE_TYPE_NUM_VALUES: Final = cef_postdataelement_type_t.PDE_TYPE_NUM_VALUES

class cef_cert_status_t(enum.IntFlag):
    """
    Supported certificate status code values. See net\\cert\\cert_status_flags.h
    for more information. CERT_STATUS_NONE is new in CEF because we use an
    enum while cert_status_flags.h uses a typedef and static const variables.
    """

    CERT_STATUS_NONE = 0

    CERT_STATUS_COMMON_NAME_INVALID = 1

    CERT_STATUS_DATE_INVALID = 2

    CERT_STATUS_AUTHORITY_INVALID = 4

    CERT_STATUS_NO_REVOCATION_MECHANISM = 16
    """
    1 << 3 is reserved for ERR_CERT_CONTAINS_ERRORS (not useful with WinHTTP).
    """

    CERT_STATUS_UNABLE_TO_CHECK_REVOCATION = 32

    CERT_STATUS_REVOKED = 64

    CERT_STATUS_INVALID = 128

    CERT_STATUS_WEAK_SIGNATURE_ALGORITHM = 0x100

    CERT_STATUS_NON_UNIQUE_NAME = 0x400
    """
    1 << 9 was used for CERT_STATUS_NOT_IN_DNS
    """

    CERT_STATUS_WEAK_KEY = 0x800

    CERT_STATUS_PINNED_KEY_MISSING = 0x2000
    """
    1 << 12 was used for CERT_STATUS_WEAK_DH_KEY
    """

    CERT_STATUS_NAME_CONSTRAINT_VIOLATION = 0x4000

    CERT_STATUS_VALIDITY_TOO_LONG = 0x8000

    CERT_STATUS_IS_EV = 0x10000
    """
    Bits 16 to 31 are for non-error statuses.
    """

    CERT_STATUS_REV_CHECKING_ENABLED = 0x20000

    CERT_STATUS_SHA1_SIGNATURE_PRESENT = 0x80000
    """
    Bit 18 was CERT_STATUS_IS_DNSSEC
    """

    CERT_STATUS_CT_COMPLIANCE_FAILED = 0x100000

CERT_STATUS_NONE: Final = cef_cert_status_t.CERT_STATUS_NONE
CERT_STATUS_COMMON_NAME_INVALID: Final = cef_cert_status_t.CERT_STATUS_COMMON_NAME_INVALID
CERT_STATUS_DATE_INVALID: Final = cef_cert_status_t.CERT_STATUS_DATE_INVALID
CERT_STATUS_AUTHORITY_INVALID: Final = cef_cert_status_t.CERT_STATUS_AUTHORITY_INVALID
CERT_STATUS_NO_REVOCATION_MECHANISM: Final = cef_cert_status_t.CERT_STATUS_NO_REVOCATION_MECHANISM
CERT_STATUS_UNABLE_TO_CHECK_REVOCATION: Final = (
    cef_cert_status_t.CERT_STATUS_UNABLE_TO_CHECK_REVOCATION
)
CERT_STATUS_REVOKED: Final = cef_cert_status_t.CERT_STATUS_REVOKED
CERT_STATUS_INVALID: Final = cef_cert_status_t.CERT_STATUS_INVALID
CERT_STATUS_WEAK_SIGNATURE_ALGORITHM: Final = cef_cert_status_t.CERT_STATUS_WEAK_SIGNATURE_ALGORITHM
CERT_STATUS_NON_UNIQUE_NAME: Final = cef_cert_status_t.CERT_STATUS_NON_UNIQUE_NAME
CERT_STATUS_WEAK_KEY: Final = cef_cert_status_t.CERT_STATUS_WEAK_KEY
CERT_STATUS_PINNED_KEY_MISSING: Final = cef_cert_status_t.CERT_STATUS_PINNED_KEY_MISSING
CERT_STATUS_NAME_CONSTRAINT_VIOLATION: Final = (
    cef_cert_status_t.CERT_STATUS_NAME_CONSTRAINT_VIOLATION
)
CERT_STATUS_VALIDITY_TOO_LONG: Final = cef_cert_status_t.CERT_STATUS_VALIDITY_TOO_LONG
CERT_STATUS_IS_EV: Final = cef_cert_status_t.CERT_STATUS_IS_EV
CERT_STATUS_REV_CHECKING_ENABLED: Final = cef_cert_status_t.CERT_STATUS_REV_CHECKING_ENABLED
CERT_STATUS_SHA1_SIGNATURE_PRESENT: Final = cef_cert_status_t.CERT_STATUS_SHA1_SIGNATURE_PRESENT
CERT_STATUS_CT_COMPLIANCE_FAILED: Final = cef_cert_status_t.CERT_STATUS_CT_COMPLIANCE_FAILED

class cef_termination_status_t(enum.IntEnum):
    """
    Process termination status values.
    """

    TS_ABNORMAL_TERMINATION = 0
    """
    Non-zero exit status.
    """

    TS_PROCESS_WAS_KILLED = 1
    """
    SIGKILL or task manager kill.
    """

    TS_PROCESS_CRASHED = 2
    """
    Segmentation fault.
    """

    TS_PROCESS_OOM = 3
    """
    Out of memory. Some platforms may use TS_PROCESS_CRASHED instead.
    """

    TS_LAUNCH_FAILED = 4
    """
    Child process never launched.
    """

    TS_INTEGRITY_FAILURE = 5
    """
    On Windows, the OS terminated the process due to code integrity failure.
    """

    TS_NUM_VALUES = 6

TS_ABNORMAL_TERMINATION: Final = cef_termination_status_t.TS_ABNORMAL_TERMINATION
TS_PROCESS_WAS_KILLED: Final = cef_termination_status_t.TS_PROCESS_WAS_KILLED
TS_PROCESS_CRASHED: Final = cef_termination_status_t.TS_PROCESS_CRASHED
TS_PROCESS_OOM: Final = cef_termination_status_t.TS_PROCESS_OOM
TS_LAUNCH_FAILED: Final = cef_termination_status_t.TS_LAUNCH_FAILED
TS_INTEGRITY_FAILURE: Final = cef_termination_status_t.TS_INTEGRITY_FAILURE
TS_NUM_VALUES: Final = cef_termination_status_t.TS_NUM_VALUES

class cef_window_open_disposition_t(enum.IntEnum):
    """
    The manner in which a link click should be opened. These constants match
    their equivalents in Chromium's window_open_disposition.h and should not be
    renumbered.
    """

    CEF_WOD_UNKNOWN = 0

    CEF_WOD_CURRENT_TAB = 1
    """
    Current tab. This is the default in most cases.
    """

    CEF_WOD_SINGLETON_TAB = 2
    """
    Indicates that only one tab with the url should exist in the same window.
    """

    CEF_WOD_NEW_FOREGROUND_TAB = 3
    """
    Shift key + Middle mouse button or meta/ctrl key while clicking.
    """

    CEF_WOD_NEW_BACKGROUND_TAB = 4
    """
    Middle mouse button or meta/ctrl key while clicking.
    """

    CEF_WOD_NEW_POPUP = 5
    """
    New popup window.
    """

    CEF_WOD_NEW_WINDOW = 6
    """
    Shift key while clicking.
    """

    CEF_WOD_SAVE_TO_DISK = 7
    """
    Alt key while clicking.
    """

    CEF_WOD_OFF_THE_RECORD = 8
    """
    New off-the-record (incognito) window.
    """

    CEF_WOD_IGNORE_ACTION = 9
    """
    Special case error condition from the renderer.
    """

    CEF_WOD_SWITCH_TO_TAB = 10
    """
    Activates an existing tab containing the url, rather than navigating.
    This is similar to SINGLETON_TAB, but searches across all windows from
    the current profile and anonymity (instead of just the current one);
    closes the current tab on switching if the current tab was the NTP with
    no session history; and behaves like CURRENT_TAB instead of
    NEW_FOREGROUND_TAB when no existing tab is found.
    """

    CEF_WOD_NEW_PICTURE_IN_PICTURE = 11
    """
    Creates a new document picture-in-picture window showing a child WebView.
    """

    CEF_WOD_NEW_SPLIT_VIEW = 12
    """
    Opens a link in a split view alongside the current tab.
    """

    CEF_WOD_NUM_VALUES = 13

CEF_WOD_UNKNOWN: Final = cef_window_open_disposition_t.CEF_WOD_UNKNOWN
CEF_WOD_CURRENT_TAB: Final = cef_window_open_disposition_t.CEF_WOD_CURRENT_TAB
CEF_WOD_SINGLETON_TAB: Final = cef_window_open_disposition_t.CEF_WOD_SINGLETON_TAB
CEF_WOD_NEW_FOREGROUND_TAB: Final = cef_window_open_disposition_t.CEF_WOD_NEW_FOREGROUND_TAB
CEF_WOD_NEW_BACKGROUND_TAB: Final = cef_window_open_disposition_t.CEF_WOD_NEW_BACKGROUND_TAB
CEF_WOD_NEW_POPUP: Final = cef_window_open_disposition_t.CEF_WOD_NEW_POPUP
CEF_WOD_NEW_WINDOW: Final = cef_window_open_disposition_t.CEF_WOD_NEW_WINDOW
CEF_WOD_SAVE_TO_DISK: Final = cef_window_open_disposition_t.CEF_WOD_SAVE_TO_DISK
CEF_WOD_OFF_THE_RECORD: Final = cef_window_open_disposition_t.CEF_WOD_OFF_THE_RECORD
CEF_WOD_IGNORE_ACTION: Final = cef_window_open_disposition_t.CEF_WOD_IGNORE_ACTION
CEF_WOD_SWITCH_TO_TAB: Final = cef_window_open_disposition_t.CEF_WOD_SWITCH_TO_TAB
CEF_WOD_NEW_PICTURE_IN_PICTURE: Final = cef_window_open_disposition_t.CEF_WOD_NEW_PICTURE_IN_PICTURE
CEF_WOD_NEW_SPLIT_VIEW: Final = cef_window_open_disposition_t.CEF_WOD_NEW_SPLIT_VIEW
CEF_WOD_NUM_VALUES: Final = cef_window_open_disposition_t.CEF_WOD_NUM_VALUES

class cef_urlrequest_status_t(enum.IntEnum):
    """
    Flags that represent CefURLRequest status.
    """

    UR_UNKNOWN = 0
    """
    Unknown status.
    """

    UR_SUCCESS = 1
    """
    Request succeeded.
    """

    UR_IO_PENDING = 2
    """
    An IO request is pending, and the caller will be informed when it is
    completed.
    """

    UR_CANCELED = 3
    """
    Request was canceled programatically.
    """

    UR_FAILED = 4
    """
    Request failed for some reason.
    """

    UR_NUM_VALUES = 5

UR_UNKNOWN: Final = cef_urlrequest_status_t.UR_UNKNOWN
UR_SUCCESS: Final = cef_urlrequest_status_t.UR_SUCCESS
UR_IO_PENDING: Final = cef_urlrequest_status_t.UR_IO_PENDING
UR_CANCELED: Final = cef_urlrequest_status_t.UR_CANCELED
UR_FAILED: Final = cef_urlrequest_status_t.UR_FAILED
UR_NUM_VALUES: Final = cef_urlrequest_status_t.UR_NUM_VALUES

class cef_response_filter_status_t(enum.IntEnum):
    """
    Return values for CefResponseFilter::Filter().
    """

    RESPONSE_FILTER_NEED_MORE_DATA = 0
    """
    Some or all of the pre-filter data was read successfully but more data is
    needed in order to continue filtering (filtered output is pending).
    """

    RESPONSE_FILTER_DONE = 1
    """
    Some or all of the pre-filter data was read successfully and all available
    filtered output has been written.
    """

    RESPONSE_FILTER_ERROR = 2
    """
    An error occurred during filtering.
    """

RESPONSE_FILTER_NEED_MORE_DATA: Final = cef_response_filter_status_t.RESPONSE_FILTER_NEED_MORE_DATA
RESPONSE_FILTER_DONE: Final = cef_response_filter_status_t.RESPONSE_FILTER_DONE
RESPONSE_FILTER_ERROR: Final = cef_response_filter_status_t.RESPONSE_FILTER_ERROR

class cef_return_value_t(enum.IntEnum):
    """
    Return value types.
    """

    RV_CANCEL = 0
    """
    Cancel immediately.
    """

    RV_CONTINUE = 1
    """
    Continue immediately.
    """

    RV_CONTINUE_ASYNC = 2
    """
    Continue asynchronously (usually via a callback).
    """

RV_CANCEL: Final = cef_return_value_t.RV_CANCEL
RV_CONTINUE: Final = cef_return_value_t.RV_CONTINUE
RV_CONTINUE_ASYNC: Final = cef_return_value_t.RV_CONTINUE_ASYNC

class cef_cookie_same_site_t(enum.IntEnum):
    """
    Cookie same site values.
    """

    CEF_COOKIE_SAME_SITE_UNSPECIFIED = 0

    CEF_COOKIE_SAME_SITE_NO_RESTRICTION = 1

    CEF_COOKIE_SAME_SITE_LAX_MODE = 2

    CEF_COOKIE_SAME_SITE_STRICT_MODE = 3

    CEF_COOKIE_SAME_SITE_NUM_VALUES = 4

CEF_COOKIE_SAME_SITE_UNSPECIFIED: Final = cef_cookie_same_site_t.CEF_COOKIE_SAME_SITE_UNSPECIFIED
CEF_COOKIE_SAME_SITE_NO_RESTRICTION: Final = (
    cef_cookie_same_site_t.CEF_COOKIE_SAME_SITE_NO_RESTRICTION
)
CEF_COOKIE_SAME_SITE_LAX_MODE: Final = cef_cookie_same_site_t.CEF_COOKIE_SAME_SITE_LAX_MODE
CEF_COOKIE_SAME_SITE_STRICT_MODE: Final = cef_cookie_same_site_t.CEF_COOKIE_SAME_SITE_STRICT_MODE
CEF_COOKIE_SAME_SITE_NUM_VALUES: Final = cef_cookie_same_site_t.CEF_COOKIE_SAME_SITE_NUM_VALUES

class cef_cookie_priority_t(enum.IntEnum):
    """
    Cookie priority values.
    """

    CEF_COOKIE_PRIORITY_LOW = -1

    CEF_COOKIE_PRIORITY_MEDIUM = 0

    CEF_COOKIE_PRIORITY_HIGH = 1

CEF_COOKIE_PRIORITY_LOW: Final = cef_cookie_priority_t.CEF_COOKIE_PRIORITY_LOW
CEF_COOKIE_PRIORITY_MEDIUM: Final = cef_cookie_priority_t.CEF_COOKIE_PRIORITY_MEDIUM
CEF_COOKIE_PRIORITY_HIGH: Final = cef_cookie_priority_t.CEF_COOKIE_PRIORITY_HIGH

class cef_v8_propertyattribute_t(enum.IntFlag):
    """
    V8 property attribute values.
    """

    V8_PROPERTY_ATTRIBUTE_NONE = 0
    """
    Writeable, Enumerable, Configurable
    """

    V8_PROPERTY_ATTRIBUTE_READONLY = 1
    """
    Not writeable
    """

    V8_PROPERTY_ATTRIBUTE_DONTENUM = 2
    """
    Not enumerable
    """

    V8_PROPERTY_ATTRIBUTE_DONTDELETE = 4
    """
    Not configurable
    """

V8_PROPERTY_ATTRIBUTE_NONE: Final = cef_v8_propertyattribute_t.V8_PROPERTY_ATTRIBUTE_NONE
V8_PROPERTY_ATTRIBUTE_READONLY: Final = cef_v8_propertyattribute_t.V8_PROPERTY_ATTRIBUTE_READONLY
V8_PROPERTY_ATTRIBUTE_DONTENUM: Final = cef_v8_propertyattribute_t.V8_PROPERTY_ATTRIBUTE_DONTENUM
V8_PROPERTY_ATTRIBUTE_DONTDELETE: Final = (
    cef_v8_propertyattribute_t.V8_PROPERTY_ATTRIBUTE_DONTDELETE
)

class cef_process_id_t(enum.IntEnum):
    """
    Existing process IDs.
    """

    PID_BROWSER = 0
    """
    Browser process.
    """

    PID_RENDERER = 1
    """
    Renderer process.
    """

PID_BROWSER: Final = cef_process_id_t.PID_BROWSER
PID_RENDERER: Final = cef_process_id_t.PID_RENDERER

class cef_value_type_t(enum.IntEnum):
    """
    Supported value types.
    """

    VTYPE_INVALID = 0

    VTYPE_NULL = 1

    VTYPE_BOOL = 2

    VTYPE_INT = 3

    VTYPE_DOUBLE = 4

    VTYPE_STRING = 5

    VTYPE_BINARY = 6

    VTYPE_DICTIONARY = 7

    VTYPE_LIST = 8

    VTYPE_NUM_VALUES = 9

VTYPE_INVALID: Final = cef_value_type_t.VTYPE_INVALID
VTYPE_NULL: Final = cef_value_type_t.VTYPE_NULL
VTYPE_BOOL: Final = cef_value_type_t.VTYPE_BOOL
VTYPE_INT: Final = cef_value_type_t.VTYPE_INT
VTYPE_DOUBLE: Final = cef_value_type_t.VTYPE_DOUBLE
VTYPE_STRING: Final = cef_value_type_t.VTYPE_STRING
VTYPE_BINARY: Final = cef_value_type_t.VTYPE_BINARY
VTYPE_DICTIONARY: Final = cef_value_type_t.VTYPE_DICTIONARY
VTYPE_LIST: Final = cef_value_type_t.VTYPE_LIST
VTYPE_NUM_VALUES: Final = cef_value_type_t.VTYPE_NUM_VALUES

class cef_dom_document_type_t(enum.IntEnum):
    """
    DOM document types.
    """

    DOM_DOCUMENT_TYPE_UNKNOWN = 0

    DOM_DOCUMENT_TYPE_HTML = 1

    DOM_DOCUMENT_TYPE_XHTML = 2

    DOM_DOCUMENT_TYPE_PLUGIN = 3

    DOM_DOCUMENT_TYPE_NUM_VALUES = 4

DOM_DOCUMENT_TYPE_UNKNOWN: Final = cef_dom_document_type_t.DOM_DOCUMENT_TYPE_UNKNOWN
DOM_DOCUMENT_TYPE_HTML: Final = cef_dom_document_type_t.DOM_DOCUMENT_TYPE_HTML
DOM_DOCUMENT_TYPE_XHTML: Final = cef_dom_document_type_t.DOM_DOCUMENT_TYPE_XHTML
DOM_DOCUMENT_TYPE_PLUGIN: Final = cef_dom_document_type_t.DOM_DOCUMENT_TYPE_PLUGIN
DOM_DOCUMENT_TYPE_NUM_VALUES: Final = cef_dom_document_type_t.DOM_DOCUMENT_TYPE_NUM_VALUES

class cef_dom_node_type_t(enum.IntEnum):
    """
    DOM node types.
    """

    DOM_NODE_TYPE_UNSUPPORTED = 0

    DOM_NODE_TYPE_ELEMENT = 1

    DOM_NODE_TYPE_ATTRIBUTE = 2

    DOM_NODE_TYPE_TEXT = 3

    DOM_NODE_TYPE_CDATA_SECTION = 4

    DOM_NODE_TYPE_PROCESSING_INSTRUCTIONS = 5

    DOM_NODE_TYPE_COMMENT = 6

    DOM_NODE_TYPE_DOCUMENT = 7

    DOM_NODE_TYPE_DOCUMENT_TYPE = 8

    DOM_NODE_TYPE_DOCUMENT_FRAGMENT = 9

    DOM_NODE_TYPE_NUM_VALUES = 10

DOM_NODE_TYPE_UNSUPPORTED: Final = cef_dom_node_type_t.DOM_NODE_TYPE_UNSUPPORTED
DOM_NODE_TYPE_ELEMENT: Final = cef_dom_node_type_t.DOM_NODE_TYPE_ELEMENT
DOM_NODE_TYPE_ATTRIBUTE: Final = cef_dom_node_type_t.DOM_NODE_TYPE_ATTRIBUTE
DOM_NODE_TYPE_TEXT: Final = cef_dom_node_type_t.DOM_NODE_TYPE_TEXT
DOM_NODE_TYPE_CDATA_SECTION: Final = cef_dom_node_type_t.DOM_NODE_TYPE_CDATA_SECTION
DOM_NODE_TYPE_PROCESSING_INSTRUCTIONS: Final = (
    cef_dom_node_type_t.DOM_NODE_TYPE_PROCESSING_INSTRUCTIONS
)
DOM_NODE_TYPE_COMMENT: Final = cef_dom_node_type_t.DOM_NODE_TYPE_COMMENT
DOM_NODE_TYPE_DOCUMENT: Final = cef_dom_node_type_t.DOM_NODE_TYPE_DOCUMENT
DOM_NODE_TYPE_DOCUMENT_TYPE: Final = cef_dom_node_type_t.DOM_NODE_TYPE_DOCUMENT_TYPE
DOM_NODE_TYPE_DOCUMENT_FRAGMENT: Final = cef_dom_node_type_t.DOM_NODE_TYPE_DOCUMENT_FRAGMENT
DOM_NODE_TYPE_NUM_VALUES: Final = cef_dom_node_type_t.DOM_NODE_TYPE_NUM_VALUES

class cef_dom_form_control_type_t(enum.IntEnum):
    """
    DOM form control types. Should be kept in sync with Chromium's
    blink::mojom::FormControlType type.
    """

    DOM_FORM_CONTROL_TYPE_UNSUPPORTED = 0

    DOM_FORM_CONTROL_TYPE_BUTTON_BUTTON = 1

    DOM_FORM_CONTROL_TYPE_BUTTON_SUBMIT = 2

    DOM_FORM_CONTROL_TYPE_BUTTON_RESET = 3

    DOM_FORM_CONTROL_TYPE_BUTTON_POPOVER = 4

    DOM_FORM_CONTROL_TYPE_FIELDSET = 5

    DOM_FORM_CONTROL_TYPE_INPUT_BUTTON = 6

    DOM_FORM_CONTROL_TYPE_INPUT_CHECKBOX = 7

    DOM_FORM_CONTROL_TYPE_INPUT_COLOR = 8

    DOM_FORM_CONTROL_TYPE_INPUT_DATE = 9

    DOM_FORM_CONTROL_TYPE_INPUT_DATETIME_LOCAL = 10

    DOM_FORM_CONTROL_TYPE_INPUT_EMAIL = 11

    DOM_FORM_CONTROL_TYPE_INPUT_FILE = 12

    DOM_FORM_CONTROL_TYPE_INPUT_HIDDEN = 13

    DOM_FORM_CONTROL_TYPE_INPUT_IMAGE = 14

    DOM_FORM_CONTROL_TYPE_INPUT_MONTH = 15

    DOM_FORM_CONTROL_TYPE_INPUT_NUMBER = 16

    DOM_FORM_CONTROL_TYPE_INPUT_PASSWORD = 17

    DOM_FORM_CONTROL_TYPE_INPUT_RADIO = 18

    DOM_FORM_CONTROL_TYPE_INPUT_RANGE = 19

    DOM_FORM_CONTROL_TYPE_INPUT_RESET = 20

    DOM_FORM_CONTROL_TYPE_INPUT_SEARCH = 21

    DOM_FORM_CONTROL_TYPE_INPUT_SUBMIT = 22

    DOM_FORM_CONTROL_TYPE_INPUT_TELEPHONE = 23

    DOM_FORM_CONTROL_TYPE_INPUT_TEXT = 24

    DOM_FORM_CONTROL_TYPE_INPUT_TIME = 25

    DOM_FORM_CONTROL_TYPE_INPUT_URL = 26

    DOM_FORM_CONTROL_TYPE_INPUT_WEEK = 27

    DOM_FORM_CONTROL_TYPE_OUTPUT = 28

    DOM_FORM_CONTROL_TYPE_SELECT_ONE = 29

    DOM_FORM_CONTROL_TYPE_SELECT_MULTIPLE = 30

    DOM_FORM_CONTROL_TYPE_TEXT_AREA = 31

    DOM_FORM_CONTROL_TYPE_NUM_VALUES = 32

DOM_FORM_CONTROL_TYPE_UNSUPPORTED: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_UNSUPPORTED
)
DOM_FORM_CONTROL_TYPE_BUTTON_BUTTON: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_BUTTON_BUTTON
)
DOM_FORM_CONTROL_TYPE_BUTTON_SUBMIT: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_BUTTON_SUBMIT
)
DOM_FORM_CONTROL_TYPE_BUTTON_RESET: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_BUTTON_RESET
)
DOM_FORM_CONTROL_TYPE_BUTTON_POPOVER: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_BUTTON_POPOVER
)
DOM_FORM_CONTROL_TYPE_FIELDSET: Final = cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_FIELDSET
DOM_FORM_CONTROL_TYPE_INPUT_BUTTON: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_BUTTON
)
DOM_FORM_CONTROL_TYPE_INPUT_CHECKBOX: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_CHECKBOX
)
DOM_FORM_CONTROL_TYPE_INPUT_COLOR: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_COLOR
)
DOM_FORM_CONTROL_TYPE_INPUT_DATE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_DATE
)
DOM_FORM_CONTROL_TYPE_INPUT_DATETIME_LOCAL: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_DATETIME_LOCAL
)
DOM_FORM_CONTROL_TYPE_INPUT_EMAIL: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_EMAIL
)
DOM_FORM_CONTROL_TYPE_INPUT_FILE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_FILE
)
DOM_FORM_CONTROL_TYPE_INPUT_HIDDEN: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_HIDDEN
)
DOM_FORM_CONTROL_TYPE_INPUT_IMAGE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_IMAGE
)
DOM_FORM_CONTROL_TYPE_INPUT_MONTH: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_MONTH
)
DOM_FORM_CONTROL_TYPE_INPUT_NUMBER: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_NUMBER
)
DOM_FORM_CONTROL_TYPE_INPUT_PASSWORD: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_PASSWORD
)
DOM_FORM_CONTROL_TYPE_INPUT_RADIO: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_RADIO
)
DOM_FORM_CONTROL_TYPE_INPUT_RANGE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_RANGE
)
DOM_FORM_CONTROL_TYPE_INPUT_RESET: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_RESET
)
DOM_FORM_CONTROL_TYPE_INPUT_SEARCH: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_SEARCH
)
DOM_FORM_CONTROL_TYPE_INPUT_SUBMIT: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_SUBMIT
)
DOM_FORM_CONTROL_TYPE_INPUT_TELEPHONE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_TELEPHONE
)
DOM_FORM_CONTROL_TYPE_INPUT_TEXT: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_TEXT
)
DOM_FORM_CONTROL_TYPE_INPUT_TIME: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_TIME
)
DOM_FORM_CONTROL_TYPE_INPUT_URL: Final = cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_URL
DOM_FORM_CONTROL_TYPE_INPUT_WEEK: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_INPUT_WEEK
)
DOM_FORM_CONTROL_TYPE_OUTPUT: Final = cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_OUTPUT
DOM_FORM_CONTROL_TYPE_SELECT_ONE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_SELECT_ONE
)
DOM_FORM_CONTROL_TYPE_SELECT_MULTIPLE: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_SELECT_MULTIPLE
)
DOM_FORM_CONTROL_TYPE_TEXT_AREA: Final = cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_TEXT_AREA
DOM_FORM_CONTROL_TYPE_NUM_VALUES: Final = (
    cef_dom_form_control_type_t.DOM_FORM_CONTROL_TYPE_NUM_VALUES
)

class cef_navigation_type_t(enum.IntEnum):
    """
    Navigation types.
    """

    NAVIGATION_LINK_CLICKED = 0

    NAVIGATION_FORM_SUBMITTED = 1

    NAVIGATION_BACK_FORWARD = 2

    NAVIGATION_RELOAD = 3

    NAVIGATION_FORM_RESUBMITTED = 4

    NAVIGATION_OTHER = 5

    NAVIGATION_NUM_VALUES = 6

NAVIGATION_LINK_CLICKED: Final = cef_navigation_type_t.NAVIGATION_LINK_CLICKED
NAVIGATION_FORM_SUBMITTED: Final = cef_navigation_type_t.NAVIGATION_FORM_SUBMITTED
NAVIGATION_BACK_FORWARD: Final = cef_navigation_type_t.NAVIGATION_BACK_FORWARD
NAVIGATION_RELOAD: Final = cef_navigation_type_t.NAVIGATION_RELOAD
NAVIGATION_FORM_RESUBMITTED: Final = cef_navigation_type_t.NAVIGATION_FORM_RESUBMITTED
NAVIGATION_OTHER: Final = cef_navigation_type_t.NAVIGATION_OTHER
NAVIGATION_NUM_VALUES: Final = cef_navigation_type_t.NAVIGATION_NUM_VALUES

class cef_download_interrupt_reason_t(enum.IntEnum):
    """
    Download interrupt reasons. Should be kept in sync with
    Chromium's download::DownloadInterruptReason type.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NONE = 0

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_FAILED = 1
    """
    Generic file operation failure.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_ACCESS_DENIED = 2
    """
    The file cannot be accessed due to security restrictions.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NO_SPACE = 3
    """
    There is not enough room on the drive.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NAME_TOO_LONG = 5
    """
    The directory or file name is too long.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_LARGE = 6
    """
    The file is too large for the file system to handle.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_VIRUS_INFECTED = 7
    """
    The file contains a virus.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TRANSIENT_ERROR = 10
    """
    The file was in use. Too many files are opened at once. We have run out of
    memory.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_BLOCKED = 11
    """
    The file was blocked due to local policy.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SECURITY_CHECK_FAILED = 12
    """
    An attempt to check the safety of the download failed due to unexpected
    reasons. See http://crbug.com/153212.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_SHORT = 13
    """
    An attempt was made to seek past the end of a file in opening
    a file (as part of resuming a previously interrupted download).
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_HASH_MISMATCH = 14
    """
    The partial file didn't match the expected hash.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SAME_AS_SOURCE = 15
    """
    The source and the target of the download were the same.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_FAILED = 20
    """
    Generic network failure.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_TIMEOUT = 21
    """
    The network operation timed out.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_DISCONNECTED = 22
    """
    The network connection has been lost.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_SERVER_DOWN = 23
    """
    The server has gone down.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_INVALID_REQUEST = 24
    """
    The network request was invalid. This may be due to the original URL or a
    redirected URL:
    - Having an unsupported scheme.
    - Being an invalid URL.
    - Being disallowed by policy.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FAILED = 30
    """
    The server indicates that the operation has failed (generic).
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_NO_RANGE = 31
    """
    The server does not support range requests.
    Internal use only:  must restart from the beginning.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_BAD_CONTENT = 33
    """
    The server does not have the requested data.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNAUTHORIZED = 34
    """
    Server didn't authorize access to resource.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CERT_PROBLEM = 35
    """
    Server certificate problem.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FORBIDDEN = 36
    """
    Server access forbidden.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNREACHABLE = 37
    """
    Unexpected server response. This might indicate that the responding server
    may not be the intended server.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CONTENT_LENGTH_MISMATCH = 38
    """
    The server sent fewer bytes than the content-length header. It may
    indicate that the connection was closed prematurely, or the Content-Length
    header was invalid. The download is only interrupted if strong validators
    are present. Otherwise, it is treated as finished.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CROSS_ORIGIN_REDIRECT = 39
    """
    An unexpected cross-origin redirect happened.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_USER_CANCELED = 40
    """
    The user canceled the download.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_USER_SHUTDOWN = 41
    """
    The user shut down the browser.
    Internal use only:  resume pending downloads if possible.
    """

    CEF_DOWNLOAD_INTERRUPT_REASON_CRASH = 50
    """
    The browser crashed.
    Internal use only:  resume pending downloads if possible.
    """

CEF_DOWNLOAD_INTERRUPT_REASON_NONE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NONE
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_FAILED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_FAILED
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_ACCESS_DENIED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_ACCESS_DENIED
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NO_SPACE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NO_SPACE
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NAME_TOO_LONG: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_NAME_TOO_LONG
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_LARGE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_LARGE
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_VIRUS_INFECTED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_VIRUS_INFECTED
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TRANSIENT_ERROR: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TRANSIENT_ERROR
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_BLOCKED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_BLOCKED
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SECURITY_CHECK_FAILED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SECURITY_CHECK_FAILED
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_SHORT: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_TOO_SHORT
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_HASH_MISMATCH: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_HASH_MISMATCH
)
CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SAME_AS_SOURCE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_FILE_SAME_AS_SOURCE
)
CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_FAILED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_FAILED
)
CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_TIMEOUT: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_TIMEOUT
)
CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_DISCONNECTED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_DISCONNECTED
)
CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_SERVER_DOWN: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_SERVER_DOWN
)
CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_INVALID_REQUEST: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_NETWORK_INVALID_REQUEST
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FAILED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FAILED
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_NO_RANGE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_NO_RANGE
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_BAD_CONTENT: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_BAD_CONTENT
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNAUTHORIZED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNAUTHORIZED
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CERT_PROBLEM: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CERT_PROBLEM
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FORBIDDEN: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_FORBIDDEN
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNREACHABLE: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_UNREACHABLE
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CONTENT_LENGTH_MISMATCH: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CONTENT_LENGTH_MISMATCH
)
CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CROSS_ORIGIN_REDIRECT: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_SERVER_CROSS_ORIGIN_REDIRECT
)
CEF_DOWNLOAD_INTERRUPT_REASON_USER_CANCELED: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_USER_CANCELED
)
CEF_DOWNLOAD_INTERRUPT_REASON_USER_SHUTDOWN: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_USER_SHUTDOWN
)
CEF_DOWNLOAD_INTERRUPT_REASON_CRASH: Final = (
    cef_download_interrupt_reason_t.CEF_DOWNLOAD_INTERRUPT_REASON_CRASH
)

class cef_pdf_print_margin_type_t(enum.IntEnum):
    """
    Margin type for PDF printing.
    """

    PDF_PRINT_MARGIN_DEFAULT = 0
    """
    Default margins of 1cm (~0.4 inches).
    """

    PDF_PRINT_MARGIN_NONE = 1
    """
    No margins.
    """

    PDF_PRINT_MARGIN_CUSTOM = 2
    """
    Custom margins using the |margin_*| values from cef_pdf_print_settings_t.
    """

PDF_PRINT_MARGIN_DEFAULT: Final = cef_pdf_print_margin_type_t.PDF_PRINT_MARGIN_DEFAULT
PDF_PRINT_MARGIN_NONE: Final = cef_pdf_print_margin_type_t.PDF_PRINT_MARGIN_NONE
PDF_PRINT_MARGIN_CUSTOM: Final = cef_pdf_print_margin_type_t.PDF_PRINT_MARGIN_CUSTOM

class cef_paint_element_type_t(enum.IntEnum):
    """
    Paint element types.
    """

    PET_VIEW = 0

    PET_POPUP = 1

PET_VIEW: Final = cef_paint_element_type_t.PET_VIEW
PET_POPUP: Final = cef_paint_element_type_t.PET_POPUP

class cef_mouse_button_type_t(enum.IntEnum):
    """
    Mouse button types.
    """

    MBT_LEFT = 0

    MBT_MIDDLE = 1

    MBT_RIGHT = 2

MBT_LEFT: Final = cef_mouse_button_type_t.MBT_LEFT
MBT_MIDDLE: Final = cef_mouse_button_type_t.MBT_MIDDLE
MBT_RIGHT: Final = cef_mouse_button_type_t.MBT_RIGHT

class cef_key_event_type_t(enum.IntEnum):
    """
    Key event types.
    """

    KEYEVENT_RAWKEYDOWN = 0
    """
    Notification that a key transitioned from "up" to "down".
    """

    KEYEVENT_KEYDOWN = 1
    """
    Notification that a key was pressed. This does not necessarily correspond
    to a character depending on the key and language. Use KEYEVENT_CHAR for
    character input.
    """

    KEYEVENT_KEYUP = 2
    """
    Notification that a key was released.
    """

    KEYEVENT_CHAR = 3
    """
    Notification that a character was typed. Use this for text input. Key
    down events may generate 0, 1, or more than one character event depending
    on the key, locale, and operating system.
    """

KEYEVENT_RAWKEYDOWN: Final = cef_key_event_type_t.KEYEVENT_RAWKEYDOWN
KEYEVENT_KEYDOWN: Final = cef_key_event_type_t.KEYEVENT_KEYDOWN
KEYEVENT_KEYUP: Final = cef_key_event_type_t.KEYEVENT_KEYUP
KEYEVENT_CHAR: Final = cef_key_event_type_t.KEYEVENT_CHAR

class cef_event_flags_t(enum.IntFlag):
    """
    Supported event bit flags.
    """

    EVENTFLAG_NONE = 0

    EVENTFLAG_CAPS_LOCK_ON = 1

    EVENTFLAG_SHIFT_DOWN = 2

    EVENTFLAG_CONTROL_DOWN = 4

    EVENTFLAG_ALT_DOWN = 8

    EVENTFLAG_LEFT_MOUSE_BUTTON = 16

    EVENTFLAG_MIDDLE_MOUSE_BUTTON = 32

    EVENTFLAG_RIGHT_MOUSE_BUTTON = 64

    EVENTFLAG_COMMAND_DOWN = 128
    """
    Mac OS-X command key.
    """

    EVENTFLAG_NUM_LOCK_ON = 0x100

    EVENTFLAG_IS_KEY_PAD = 0x200

    EVENTFLAG_IS_LEFT = 0x400

    EVENTFLAG_IS_RIGHT = 0x800

    EVENTFLAG_ALTGR_DOWN = 0x1000

    EVENTFLAG_IS_REPEAT = 0x2000

    EVENTFLAG_PRECISION_SCROLLING_DELTA = 0x4000

    EVENTFLAG_SCROLL_BY_PAGE = 0x8000

EVENTFLAG_NONE: Final = cef_event_flags_t.EVENTFLAG_NONE
EVENTFLAG_CAPS_LOCK_ON: Final = cef_event_flags_t.EVENTFLAG_CAPS_LOCK_ON
EVENTFLAG_SHIFT_DOWN: Final = cef_event_flags_t.EVENTFLAG_SHIFT_DOWN
EVENTFLAG_CONTROL_DOWN: Final = cef_event_flags_t.EVENTFLAG_CONTROL_DOWN
EVENTFLAG_ALT_DOWN: Final = cef_event_flags_t.EVENTFLAG_ALT_DOWN
EVENTFLAG_LEFT_MOUSE_BUTTON: Final = cef_event_flags_t.EVENTFLAG_LEFT_MOUSE_BUTTON
EVENTFLAG_MIDDLE_MOUSE_BUTTON: Final = cef_event_flags_t.EVENTFLAG_MIDDLE_MOUSE_BUTTON
EVENTFLAG_RIGHT_MOUSE_BUTTON: Final = cef_event_flags_t.EVENTFLAG_RIGHT_MOUSE_BUTTON
EVENTFLAG_COMMAND_DOWN: Final = cef_event_flags_t.EVENTFLAG_COMMAND_DOWN
EVENTFLAG_NUM_LOCK_ON: Final = cef_event_flags_t.EVENTFLAG_NUM_LOCK_ON
EVENTFLAG_IS_KEY_PAD: Final = cef_event_flags_t.EVENTFLAG_IS_KEY_PAD
EVENTFLAG_IS_LEFT: Final = cef_event_flags_t.EVENTFLAG_IS_LEFT
EVENTFLAG_IS_RIGHT: Final = cef_event_flags_t.EVENTFLAG_IS_RIGHT
EVENTFLAG_ALTGR_DOWN: Final = cef_event_flags_t.EVENTFLAG_ALTGR_DOWN
EVENTFLAG_IS_REPEAT: Final = cef_event_flags_t.EVENTFLAG_IS_REPEAT
EVENTFLAG_PRECISION_SCROLLING_DELTA: Final = cef_event_flags_t.EVENTFLAG_PRECISION_SCROLLING_DELTA
EVENTFLAG_SCROLL_BY_PAGE: Final = cef_event_flags_t.EVENTFLAG_SCROLL_BY_PAGE

class cef_drag_operations_mask_t(enum.IntFlag):
    """
    "Verb" of a drag-and-drop operation as negotiated between the source and
    destination. These constants match their equivalents in WebCore's
    DragActions.h and should not be renumbered.
    """

    DRAG_OPERATION_NONE = 0

    DRAG_OPERATION_COPY = 1

    DRAG_OPERATION_LINK = 2

    DRAG_OPERATION_GENERIC = 4

    DRAG_OPERATION_PRIVATE = 8

    DRAG_OPERATION_MOVE = 16

    DRAG_OPERATION_DELETE = 32

    DRAG_OPERATION_EVERY = 0xFFFFFFFF

DRAG_OPERATION_NONE: Final = cef_drag_operations_mask_t.DRAG_OPERATION_NONE
DRAG_OPERATION_COPY: Final = cef_drag_operations_mask_t.DRAG_OPERATION_COPY
DRAG_OPERATION_LINK: Final = cef_drag_operations_mask_t.DRAG_OPERATION_LINK
DRAG_OPERATION_GENERIC: Final = cef_drag_operations_mask_t.DRAG_OPERATION_GENERIC
DRAG_OPERATION_PRIVATE: Final = cef_drag_operations_mask_t.DRAG_OPERATION_PRIVATE
DRAG_OPERATION_MOVE: Final = cef_drag_operations_mask_t.DRAG_OPERATION_MOVE
DRAG_OPERATION_DELETE: Final = cef_drag_operations_mask_t.DRAG_OPERATION_DELETE
DRAG_OPERATION_EVERY: Final = cef_drag_operations_mask_t.DRAG_OPERATION_EVERY

class cef_menu_id_t(enum.IntEnum):
    """
    Supported menu IDs. Non-English translations can be provided for the
    IDS_MENU_* strings in CefResourceBundleHandler::GetLocalizedString().
    """

    MENU_ID_BACK = 100
    """
    Navigation.
    """

    MENU_ID_FORWARD = 101

    MENU_ID_RELOAD = 102

    MENU_ID_RELOAD_NOCACHE = 103

    MENU_ID_STOPLOAD = 104

    MENU_ID_UNDO = 110
    """
    Editing.
    """

    MENU_ID_REDO = 111

    MENU_ID_CUT = 112

    MENU_ID_COPY = 113

    MENU_ID_PASTE = 114

    MENU_ID_PASTE_MATCH_STYLE = 115

    MENU_ID_DELETE = 116

    MENU_ID_SELECT_ALL = 117

    MENU_ID_FIND = 130
    """
    Miscellaneous.
    """

    MENU_ID_PRINT = 131

    MENU_ID_VIEW_SOURCE = 132

    MENU_ID_SPELLCHECK_SUGGESTION_0 = 200
    """
    Spell checking word correction suggestions.
    """

    MENU_ID_SPELLCHECK_SUGGESTION_1 = 201

    MENU_ID_SPELLCHECK_SUGGESTION_2 = 202

    MENU_ID_SPELLCHECK_SUGGESTION_3 = 203

    MENU_ID_SPELLCHECK_SUGGESTION_4 = 204

    MENU_ID_SPELLCHECK_SUGGESTION_LAST = 204

    MENU_ID_NO_SPELLING_SUGGESTIONS = 205

    MENU_ID_ADD_TO_DICTIONARY = 206

    MENU_ID_CUSTOM_FIRST = 220
    """
    Custom menu items originating from the renderer process.
    """

    MENU_ID_CUSTOM_LAST = 250

    MENU_ID_USER_FIRST = 26500
    """
    All user-defined menu IDs should come between MENU_ID_USER_FIRST and
    MENU_ID_USER_LAST to avoid overlapping the Chromium and CEF ID ranges
    defined in the tools/gritsettings/resource_ids file.
    """

    MENU_ID_USER_LAST = 28500

MENU_ID_BACK: Final = cef_menu_id_t.MENU_ID_BACK
MENU_ID_FORWARD: Final = cef_menu_id_t.MENU_ID_FORWARD
MENU_ID_RELOAD: Final = cef_menu_id_t.MENU_ID_RELOAD
MENU_ID_RELOAD_NOCACHE: Final = cef_menu_id_t.MENU_ID_RELOAD_NOCACHE
MENU_ID_STOPLOAD: Final = cef_menu_id_t.MENU_ID_STOPLOAD
MENU_ID_UNDO: Final = cef_menu_id_t.MENU_ID_UNDO
MENU_ID_REDO: Final = cef_menu_id_t.MENU_ID_REDO
MENU_ID_CUT: Final = cef_menu_id_t.MENU_ID_CUT
MENU_ID_COPY: Final = cef_menu_id_t.MENU_ID_COPY
MENU_ID_PASTE: Final = cef_menu_id_t.MENU_ID_PASTE
MENU_ID_PASTE_MATCH_STYLE: Final = cef_menu_id_t.MENU_ID_PASTE_MATCH_STYLE
MENU_ID_DELETE: Final = cef_menu_id_t.MENU_ID_DELETE
MENU_ID_SELECT_ALL: Final = cef_menu_id_t.MENU_ID_SELECT_ALL
MENU_ID_FIND: Final = cef_menu_id_t.MENU_ID_FIND
MENU_ID_PRINT: Final = cef_menu_id_t.MENU_ID_PRINT
MENU_ID_VIEW_SOURCE: Final = cef_menu_id_t.MENU_ID_VIEW_SOURCE
MENU_ID_SPELLCHECK_SUGGESTION_0: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_0
MENU_ID_SPELLCHECK_SUGGESTION_1: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_1
MENU_ID_SPELLCHECK_SUGGESTION_2: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_2
MENU_ID_SPELLCHECK_SUGGESTION_3: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_3
MENU_ID_SPELLCHECK_SUGGESTION_4: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_4
MENU_ID_SPELLCHECK_SUGGESTION_LAST: Final = cef_menu_id_t.MENU_ID_SPELLCHECK_SUGGESTION_LAST
MENU_ID_NO_SPELLING_SUGGESTIONS: Final = cef_menu_id_t.MENU_ID_NO_SPELLING_SUGGESTIONS
MENU_ID_ADD_TO_DICTIONARY: Final = cef_menu_id_t.MENU_ID_ADD_TO_DICTIONARY
MENU_ID_CUSTOM_FIRST: Final = cef_menu_id_t.MENU_ID_CUSTOM_FIRST
MENU_ID_CUSTOM_LAST: Final = cef_menu_id_t.MENU_ID_CUSTOM_LAST
MENU_ID_USER_FIRST: Final = cef_menu_id_t.MENU_ID_USER_FIRST
MENU_ID_USER_LAST: Final = cef_menu_id_t.MENU_ID_USER_LAST

class cef_menu_item_type_t(enum.IntEnum):
    """
    Supported menu item types.
    """

    MENUITEMTYPE_NONE = 0

    MENUITEMTYPE_COMMAND = 1

    MENUITEMTYPE_CHECK = 2

    MENUITEMTYPE_RADIO = 3

    MENUITEMTYPE_SEPARATOR = 4

    MENUITEMTYPE_SUBMENU = 5

MENUITEMTYPE_NONE: Final = cef_menu_item_type_t.MENUITEMTYPE_NONE
MENUITEMTYPE_COMMAND: Final = cef_menu_item_type_t.MENUITEMTYPE_COMMAND
MENUITEMTYPE_CHECK: Final = cef_menu_item_type_t.MENUITEMTYPE_CHECK
MENUITEMTYPE_RADIO: Final = cef_menu_item_type_t.MENUITEMTYPE_RADIO
MENUITEMTYPE_SEPARATOR: Final = cef_menu_item_type_t.MENUITEMTYPE_SEPARATOR
MENUITEMTYPE_SUBMENU: Final = cef_menu_item_type_t.MENUITEMTYPE_SUBMENU

class cef_context_menu_type_flags_t(enum.IntFlag):
    """
    Supported context menu type flags.
    """

    CM_TYPEFLAG_NONE = 0
    """
    No node is selected.
    """

    CM_TYPEFLAG_PAGE = 1
    """
    The top page is selected.
    """

    CM_TYPEFLAG_FRAME = 2
    """
    A subframe page is selected.
    """

    CM_TYPEFLAG_LINK = 4
    """
    A link is selected.
    """

    CM_TYPEFLAG_MEDIA = 8
    """
    A media node is selected.
    """

    CM_TYPEFLAG_SELECTION = 16
    """
    There is a textual or mixed selection that is selected.
    """

    CM_TYPEFLAG_EDITABLE = 32
    """
    An editable element is selected.
    """

CM_TYPEFLAG_NONE: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_NONE
CM_TYPEFLAG_PAGE: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_PAGE
CM_TYPEFLAG_FRAME: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_FRAME
CM_TYPEFLAG_LINK: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_LINK
CM_TYPEFLAG_MEDIA: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_MEDIA
CM_TYPEFLAG_SELECTION: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_SELECTION
CM_TYPEFLAG_EDITABLE: Final = cef_context_menu_type_flags_t.CM_TYPEFLAG_EDITABLE

class cef_context_menu_media_type_t(enum.IntEnum):
    """
    Supported context menu media types. These constants match their equivalents
    in Chromium's ContextMenuDataMediaType and should not be renumbered.
    """

    CM_MEDIATYPE_NONE = 0
    """
    No special node is in context.
    """

    CM_MEDIATYPE_IMAGE = 1
    """
    An image node is selected.
    """

    CM_MEDIATYPE_VIDEO = 2
    """
    A video node is selected.
    """

    CM_MEDIATYPE_AUDIO = 3
    """
    An audio node is selected.
    """

    CM_MEDIATYPE_CANVAS = 4
    """
    An canvas node is selected.
    """

    CM_MEDIATYPE_FILE = 5
    """
    A file node is selected.
    """

    CM_MEDIATYPE_PLUGIN = 6
    """
    A plugin node is selected.
    """

    CM_MEDIATYPE_NUM_VALUES = 7

CM_MEDIATYPE_NONE: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_NONE
CM_MEDIATYPE_IMAGE: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_IMAGE
CM_MEDIATYPE_VIDEO: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_VIDEO
CM_MEDIATYPE_AUDIO: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_AUDIO
CM_MEDIATYPE_CANVAS: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_CANVAS
CM_MEDIATYPE_FILE: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_FILE
CM_MEDIATYPE_PLUGIN: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_PLUGIN
CM_MEDIATYPE_NUM_VALUES: Final = cef_context_menu_media_type_t.CM_MEDIATYPE_NUM_VALUES

class cef_context_menu_media_state_flags_t(enum.IntFlag):
    """
    Supported context menu media state bit flags. These constants match their
    equivalents in Chromium's ContextMenuData::MediaFlags and should not be
    renumbered.
    """

    CM_MEDIAFLAG_NONE = 0

    CM_MEDIAFLAG_IN_ERROR = 1

    CM_MEDIAFLAG_PAUSED = 2

    CM_MEDIAFLAG_MUTED = 4

    CM_MEDIAFLAG_LOOP = 8

    CM_MEDIAFLAG_CAN_SAVE = 16

    CM_MEDIAFLAG_HAS_AUDIO = 32

    CM_MEDIAFLAG_CAN_TOGGLE_CONTROLS = 64

    CM_MEDIAFLAG_CONTROLS = 128

    CM_MEDIAFLAG_CAN_PRINT = 0x100

    CM_MEDIAFLAG_CAN_ROTATE = 0x200

    CM_MEDIAFLAG_CAN_PICTURE_IN_PICTURE = 0x400

    CM_MEDIAFLAG_PICTURE_IN_PICTURE = 0x800

    CM_MEDIAFLAG_CAN_LOOP = 0x1000

CM_MEDIAFLAG_NONE: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_NONE
CM_MEDIAFLAG_IN_ERROR: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_IN_ERROR
CM_MEDIAFLAG_PAUSED: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_PAUSED
CM_MEDIAFLAG_MUTED: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_MUTED
CM_MEDIAFLAG_LOOP: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_LOOP
CM_MEDIAFLAG_CAN_SAVE: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_SAVE
CM_MEDIAFLAG_HAS_AUDIO: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_HAS_AUDIO
CM_MEDIAFLAG_CAN_TOGGLE_CONTROLS: Final = (
    cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_TOGGLE_CONTROLS
)
CM_MEDIAFLAG_CONTROLS: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CONTROLS
CM_MEDIAFLAG_CAN_PRINT: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_PRINT
CM_MEDIAFLAG_CAN_ROTATE: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_ROTATE
CM_MEDIAFLAG_CAN_PICTURE_IN_PICTURE: Final = (
    cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_PICTURE_IN_PICTURE
)
CM_MEDIAFLAG_PICTURE_IN_PICTURE: Final = (
    cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_PICTURE_IN_PICTURE
)
CM_MEDIAFLAG_CAN_LOOP: Final = cef_context_menu_media_state_flags_t.CM_MEDIAFLAG_CAN_LOOP

class cef_context_menu_edit_state_flags_t(enum.IntFlag):
    """
    Supported context menu edit state bit flags. These constants match their
    equivalents in Chromium's ContextMenuDataEditFlags and should not be
    renumbered.
    """

    CM_EDITFLAG_NONE = 0

    CM_EDITFLAG_CAN_UNDO = 1

    CM_EDITFLAG_CAN_REDO = 2

    CM_EDITFLAG_CAN_CUT = 4

    CM_EDITFLAG_CAN_COPY = 8

    CM_EDITFLAG_CAN_PASTE = 16

    CM_EDITFLAG_CAN_DELETE = 32

    CM_EDITFLAG_CAN_SELECT_ALL = 64

    CM_EDITFLAG_CAN_TRANSLATE = 128

    CM_EDITFLAG_CAN_EDIT_RICHLY = 0x100

CM_EDITFLAG_NONE: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_NONE
CM_EDITFLAG_CAN_UNDO: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_UNDO
CM_EDITFLAG_CAN_REDO: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_REDO
CM_EDITFLAG_CAN_CUT: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_CUT
CM_EDITFLAG_CAN_COPY: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_COPY
CM_EDITFLAG_CAN_PASTE: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_PASTE
CM_EDITFLAG_CAN_DELETE: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_DELETE
CM_EDITFLAG_CAN_SELECT_ALL: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_SELECT_ALL
CM_EDITFLAG_CAN_TRANSLATE: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_TRANSLATE
CM_EDITFLAG_CAN_EDIT_RICHLY: Final = cef_context_menu_edit_state_flags_t.CM_EDITFLAG_CAN_EDIT_RICHLY

class cef_quick_menu_edit_state_flags_t(enum.IntFlag):
    """
    Supported quick menu state bit flags.
    """

    QM_EDITFLAG_NONE = 0

    QM_EDITFLAG_CAN_ELLIPSIS = 1

    QM_EDITFLAG_CAN_CUT = 2

    QM_EDITFLAG_CAN_COPY = 4

    QM_EDITFLAG_CAN_PASTE = 8

QM_EDITFLAG_NONE: Final = cef_quick_menu_edit_state_flags_t.QM_EDITFLAG_NONE
QM_EDITFLAG_CAN_ELLIPSIS: Final = cef_quick_menu_edit_state_flags_t.QM_EDITFLAG_CAN_ELLIPSIS
QM_EDITFLAG_CAN_CUT: Final = cef_quick_menu_edit_state_flags_t.QM_EDITFLAG_CAN_CUT
QM_EDITFLAG_CAN_COPY: Final = cef_quick_menu_edit_state_flags_t.QM_EDITFLAG_CAN_COPY
QM_EDITFLAG_CAN_PASTE: Final = cef_quick_menu_edit_state_flags_t.QM_EDITFLAG_CAN_PASTE

class cef_focus_source_t(enum.IntEnum):
    """
    Focus sources.
    """

    FOCUS_SOURCE_NAVIGATION = 0
    """
    The source is explicit navigation via the API (LoadURL(), etc).
    """

    FOCUS_SOURCE_SYSTEM = 1
    """
    The source is a system-generated focus event.
    """

    FOCUS_SOURCE_NUM_VALUES = 2

FOCUS_SOURCE_NAVIGATION: Final = cef_focus_source_t.FOCUS_SOURCE_NAVIGATION
FOCUS_SOURCE_SYSTEM: Final = cef_focus_source_t.FOCUS_SOURCE_SYSTEM
FOCUS_SOURCE_NUM_VALUES: Final = cef_focus_source_t.FOCUS_SOURCE_NUM_VALUES

class cef_alpha_type_t(enum.IntEnum):
    """
    Describes how to interpret the alpha component of a pixel.
    """

    CEF_ALPHA_TYPE_OPAQUE = 0
    """
    No transparency. The alpha component is ignored.
    """

    CEF_ALPHA_TYPE_PREMULTIPLIED = 1
    """
    Transparency with pre-multiplied alpha component.
    """

    CEF_ALPHA_TYPE_POSTMULTIPLIED = 2
    """
    Transparency with post-multiplied alpha component.
    """

CEF_ALPHA_TYPE_OPAQUE: Final = cef_alpha_type_t.CEF_ALPHA_TYPE_OPAQUE
CEF_ALPHA_TYPE_PREMULTIPLIED: Final = cef_alpha_type_t.CEF_ALPHA_TYPE_PREMULTIPLIED
CEF_ALPHA_TYPE_POSTMULTIPLIED: Final = cef_alpha_type_t.CEF_ALPHA_TYPE_POSTMULTIPLIED

class cef_menu_anchor_position_t(enum.IntEnum):
    """
    Specifies how a menu will be anchored for non-RTL languages. The opposite
    position will be used for RTL languages.
    """

    CEF_MENU_ANCHOR_TOPLEFT = 0

    CEF_MENU_ANCHOR_TOPRIGHT = 1

    CEF_MENU_ANCHOR_BOTTOMCENTER = 2

    CEF_MENU_ANCHOR_NUM_VALUES = 3

CEF_MENU_ANCHOR_TOPLEFT: Final = cef_menu_anchor_position_t.CEF_MENU_ANCHOR_TOPLEFT
CEF_MENU_ANCHOR_TOPRIGHT: Final = cef_menu_anchor_position_t.CEF_MENU_ANCHOR_TOPRIGHT
CEF_MENU_ANCHOR_BOTTOMCENTER: Final = cef_menu_anchor_position_t.CEF_MENU_ANCHOR_BOTTOMCENTER
CEF_MENU_ANCHOR_NUM_VALUES: Final = cef_menu_anchor_position_t.CEF_MENU_ANCHOR_NUM_VALUES

class cef_menu_color_type_t(enum.IntEnum):
    """
    Supported color types for menu items.
    """

    CEF_MENU_COLOR_TEXT = 0

    CEF_MENU_COLOR_TEXT_HOVERED = 1

    CEF_MENU_COLOR_TEXT_ACCELERATOR = 2

    CEF_MENU_COLOR_TEXT_ACCELERATOR_HOVERED = 3

    CEF_MENU_COLOR_BACKGROUND = 4

    CEF_MENU_COLOR_BACKGROUND_HOVERED = 5

    CEF_MENU_COLOR_NUM_VALUES = 6

CEF_MENU_COLOR_TEXT: Final = cef_menu_color_type_t.CEF_MENU_COLOR_TEXT
CEF_MENU_COLOR_TEXT_HOVERED: Final = cef_menu_color_type_t.CEF_MENU_COLOR_TEXT_HOVERED
CEF_MENU_COLOR_TEXT_ACCELERATOR: Final = cef_menu_color_type_t.CEF_MENU_COLOR_TEXT_ACCELERATOR
CEF_MENU_COLOR_TEXT_ACCELERATOR_HOVERED: Final = (
    cef_menu_color_type_t.CEF_MENU_COLOR_TEXT_ACCELERATOR_HOVERED
)
CEF_MENU_COLOR_BACKGROUND: Final = cef_menu_color_type_t.CEF_MENU_COLOR_BACKGROUND
CEF_MENU_COLOR_BACKGROUND_HOVERED: Final = cef_menu_color_type_t.CEF_MENU_COLOR_BACKGROUND_HOVERED
CEF_MENU_COLOR_NUM_VALUES: Final = cef_menu_color_type_t.CEF_MENU_COLOR_NUM_VALUES

class cef_cursor_type_t(enum.IntEnum):
    """
    Cursor type values.
    """

    CT_POINTER = 0

    CT_CROSS = 1

    CT_HAND = 2

    CT_IBEAM = 3

    CT_WAIT = 4

    CT_HELP = 5

    CT_EASTRESIZE = 6

    CT_NORTHRESIZE = 7

    CT_NORTHEASTRESIZE = 8

    CT_NORTHWESTRESIZE = 9

    CT_SOUTHRESIZE = 10

    CT_SOUTHEASTRESIZE = 11

    CT_SOUTHWESTRESIZE = 12

    CT_WESTRESIZE = 13

    CT_NORTHSOUTHRESIZE = 14

    CT_EASTWESTRESIZE = 15

    CT_NORTHEASTSOUTHWESTRESIZE = 16

    CT_NORTHWESTSOUTHEASTRESIZE = 17

    CT_COLUMNRESIZE = 18

    CT_ROWRESIZE = 19

    CT_MIDDLEPANNING = 20

    CT_EASTPANNING = 21

    CT_NORTHPANNING = 22

    CT_NORTHEASTPANNING = 23

    CT_NORTHWESTPANNING = 24

    CT_SOUTHPANNING = 25

    CT_SOUTHEASTPANNING = 26

    CT_SOUTHWESTPANNING = 27

    CT_WESTPANNING = 28

    CT_MOVE = 29

    CT_VERTICALTEXT = 30

    CT_CELL = 31

    CT_CONTEXTMENU = 32

    CT_ALIAS = 33

    CT_PROGRESS = 34

    CT_NODROP = 35

    CT_COPY = 36

    CT_NONE = 37

    CT_NOTALLOWED = 38

    CT_ZOOMIN = 39

    CT_ZOOMOUT = 40

    CT_GRAB = 41

    CT_GRABBING = 42

    CT_MIDDLE_PANNING_VERTICAL = 43

    CT_MIDDLE_PANNING_HORIZONTAL = 44

    CT_CUSTOM = 45

    CT_DND_NONE = 46

    CT_DND_MOVE = 47

    CT_DND_COPY = 48

    CT_DND_LINK = 49

    CT_NUM_VALUES = 50

CT_POINTER: Final = cef_cursor_type_t.CT_POINTER
CT_CROSS: Final = cef_cursor_type_t.CT_CROSS
CT_HAND: Final = cef_cursor_type_t.CT_HAND
CT_IBEAM: Final = cef_cursor_type_t.CT_IBEAM
CT_WAIT: Final = cef_cursor_type_t.CT_WAIT
CT_HELP: Final = cef_cursor_type_t.CT_HELP
CT_EASTRESIZE: Final = cef_cursor_type_t.CT_EASTRESIZE
CT_NORTHRESIZE: Final = cef_cursor_type_t.CT_NORTHRESIZE
CT_NORTHEASTRESIZE: Final = cef_cursor_type_t.CT_NORTHEASTRESIZE
CT_NORTHWESTRESIZE: Final = cef_cursor_type_t.CT_NORTHWESTRESIZE
CT_SOUTHRESIZE: Final = cef_cursor_type_t.CT_SOUTHRESIZE
CT_SOUTHEASTRESIZE: Final = cef_cursor_type_t.CT_SOUTHEASTRESIZE
CT_SOUTHWESTRESIZE: Final = cef_cursor_type_t.CT_SOUTHWESTRESIZE
CT_WESTRESIZE: Final = cef_cursor_type_t.CT_WESTRESIZE
CT_NORTHSOUTHRESIZE: Final = cef_cursor_type_t.CT_NORTHSOUTHRESIZE
CT_EASTWESTRESIZE: Final = cef_cursor_type_t.CT_EASTWESTRESIZE
CT_NORTHEASTSOUTHWESTRESIZE: Final = cef_cursor_type_t.CT_NORTHEASTSOUTHWESTRESIZE
CT_NORTHWESTSOUTHEASTRESIZE: Final = cef_cursor_type_t.CT_NORTHWESTSOUTHEASTRESIZE
CT_COLUMNRESIZE: Final = cef_cursor_type_t.CT_COLUMNRESIZE
CT_ROWRESIZE: Final = cef_cursor_type_t.CT_ROWRESIZE
CT_MIDDLEPANNING: Final = cef_cursor_type_t.CT_MIDDLEPANNING
CT_EASTPANNING: Final = cef_cursor_type_t.CT_EASTPANNING
CT_NORTHPANNING: Final = cef_cursor_type_t.CT_NORTHPANNING
CT_NORTHEASTPANNING: Final = cef_cursor_type_t.CT_NORTHEASTPANNING
CT_NORTHWESTPANNING: Final = cef_cursor_type_t.CT_NORTHWESTPANNING
CT_SOUTHPANNING: Final = cef_cursor_type_t.CT_SOUTHPANNING
CT_SOUTHEASTPANNING: Final = cef_cursor_type_t.CT_SOUTHEASTPANNING
CT_SOUTHWESTPANNING: Final = cef_cursor_type_t.CT_SOUTHWESTPANNING
CT_WESTPANNING: Final = cef_cursor_type_t.CT_WESTPANNING
CT_MOVE: Final = cef_cursor_type_t.CT_MOVE
CT_VERTICALTEXT: Final = cef_cursor_type_t.CT_VERTICALTEXT
CT_CELL: Final = cef_cursor_type_t.CT_CELL
CT_CONTEXTMENU: Final = cef_cursor_type_t.CT_CONTEXTMENU
CT_ALIAS: Final = cef_cursor_type_t.CT_ALIAS
CT_PROGRESS: Final = cef_cursor_type_t.CT_PROGRESS
CT_NODROP: Final = cef_cursor_type_t.CT_NODROP
CT_COPY: Final = cef_cursor_type_t.CT_COPY
CT_NONE: Final = cef_cursor_type_t.CT_NONE
CT_NOTALLOWED: Final = cef_cursor_type_t.CT_NOTALLOWED
CT_ZOOMIN: Final = cef_cursor_type_t.CT_ZOOMIN
CT_ZOOMOUT: Final = cef_cursor_type_t.CT_ZOOMOUT
CT_GRAB: Final = cef_cursor_type_t.CT_GRAB
CT_GRABBING: Final = cef_cursor_type_t.CT_GRABBING
CT_MIDDLE_PANNING_VERTICAL: Final = cef_cursor_type_t.CT_MIDDLE_PANNING_VERTICAL
CT_MIDDLE_PANNING_HORIZONTAL: Final = cef_cursor_type_t.CT_MIDDLE_PANNING_HORIZONTAL
CT_CUSTOM: Final = cef_cursor_type_t.CT_CUSTOM
CT_DND_NONE: Final = cef_cursor_type_t.CT_DND_NONE
CT_DND_MOVE: Final = cef_cursor_type_t.CT_DND_MOVE
CT_DND_COPY: Final = cef_cursor_type_t.CT_DND_COPY
CT_DND_LINK: Final = cef_cursor_type_t.CT_DND_LINK
CT_NUM_VALUES: Final = cef_cursor_type_t.CT_NUM_VALUES

class cef_jsdialog_type_t(enum.IntEnum):
    """
    Supported JavaScript dialog types.
    """

    JSDIALOGTYPE_ALERT = 0

    JSDIALOGTYPE_CONFIRM = 1

    JSDIALOGTYPE_PROMPT = 2

    JSDIALOGTYPE_NUM_VALUES = 3

JSDIALOGTYPE_ALERT: Final = cef_jsdialog_type_t.JSDIALOGTYPE_ALERT
JSDIALOGTYPE_CONFIRM: Final = cef_jsdialog_type_t.JSDIALOGTYPE_CONFIRM
JSDIALOGTYPE_PROMPT: Final = cef_jsdialog_type_t.JSDIALOGTYPE_PROMPT
JSDIALOGTYPE_NUM_VALUES: Final = cef_jsdialog_type_t.JSDIALOGTYPE_NUM_VALUES

class cef_file_dialog_mode_t(enum.IntEnum):
    """
    Supported file dialog modes.
    """

    FILE_DIALOG_OPEN = 0
    """
    Requires that the file exists before allowing the user to pick it.
    """

    FILE_DIALOG_OPEN_MULTIPLE = 1
    """
    Like Open, but allows picking multiple files to open.
    """

    FILE_DIALOG_OPEN_FOLDER = 2
    """
    Like Open, but selects a folder to open.
    """

    FILE_DIALOG_SAVE = 3
    """
    Allows picking a nonexistent file, and prompts to overwrite if the file
    already exists.
    """

    FILE_DIALOG_NUM_VALUES = 4

FILE_DIALOG_OPEN: Final = cef_file_dialog_mode_t.FILE_DIALOG_OPEN
FILE_DIALOG_OPEN_MULTIPLE: Final = cef_file_dialog_mode_t.FILE_DIALOG_OPEN_MULTIPLE
FILE_DIALOG_OPEN_FOLDER: Final = cef_file_dialog_mode_t.FILE_DIALOG_OPEN_FOLDER
FILE_DIALOG_SAVE: Final = cef_file_dialog_mode_t.FILE_DIALOG_SAVE
FILE_DIALOG_NUM_VALUES: Final = cef_file_dialog_mode_t.FILE_DIALOG_NUM_VALUES

class cef_ssl_version_t(enum.IntEnum):
    """
    Supported SSL version values. See net/ssl/ssl_connection_status_flags.h
    for more information.
    """

    SSL_CONNECTION_VERSION_UNKNOWN = 0
    """
    Unknown SSL version.
    """

    SSL_CONNECTION_VERSION_SSL2 = 1

    SSL_CONNECTION_VERSION_SSL3 = 2

    SSL_CONNECTION_VERSION_TLS1 = 3

    SSL_CONNECTION_VERSION_TLS1_1 = 4

    SSL_CONNECTION_VERSION_TLS1_2 = 5

    SSL_CONNECTION_VERSION_TLS1_3 = 6

    SSL_CONNECTION_VERSION_QUIC = 7

    SSL_CONNECTION_VERSION_NUM_VALUES = 8

SSL_CONNECTION_VERSION_UNKNOWN: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_UNKNOWN
SSL_CONNECTION_VERSION_SSL2: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_SSL2
SSL_CONNECTION_VERSION_SSL3: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_SSL3
SSL_CONNECTION_VERSION_TLS1: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_TLS1
SSL_CONNECTION_VERSION_TLS1_1: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_TLS1_1
SSL_CONNECTION_VERSION_TLS1_2: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_TLS1_2
SSL_CONNECTION_VERSION_TLS1_3: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_TLS1_3
SSL_CONNECTION_VERSION_QUIC: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_QUIC
SSL_CONNECTION_VERSION_NUM_VALUES: Final = cef_ssl_version_t.SSL_CONNECTION_VERSION_NUM_VALUES

class cef_ssl_content_status_t(enum.IntFlag):
    """
    Supported SSL content status flags. See content/public/common/ssl_status.h
    for more information.
    """

    SSL_CONTENT_NORMAL_CONTENT = 0

    SSL_CONTENT_DISPLAYED_INSECURE_CONTENT = 1

    SSL_CONTENT_RAN_INSECURE_CONTENT = 2

SSL_CONTENT_NORMAL_CONTENT: Final = cef_ssl_content_status_t.SSL_CONTENT_NORMAL_CONTENT
SSL_CONTENT_DISPLAYED_INSECURE_CONTENT: Final = (
    cef_ssl_content_status_t.SSL_CONTENT_DISPLAYED_INSECURE_CONTENT
)
SSL_CONTENT_RAN_INSECURE_CONTENT: Final = cef_ssl_content_status_t.SSL_CONTENT_RAN_INSECURE_CONTENT

class cef_chrome_page_action_icon_type_t(enum.IntEnum):
    """
    Chrome page action icon types. Should be kept in sync with Chromium's
    PageActionIconType type.
    """

    CEF_CPAIT_BOOKMARK_STAR = 0

    CEF_CPAIT_CLICK_TO_CALL = 1

    CEF_CPAIT_COOKIE_CONTROLS = 2

    CEF_CPAIT_FILE_SYSTEM_ACCESS = 3

    CEF_CPAIT_FIND = 4

    CEF_CPAIT_MEMORY_SAVER = 5

    CEF_CPAIT_INTENT_PICKER = 6

    CEF_CPAIT_LOCAL_CARD_MIGRATION = 7

    CEF_CPAIT_MANAGE_PASSWORDS = 8

    CEF_CPAIT_PAYMENTS_OFFER_NOTIFICATION = 9

    CEF_CPAIT_PRICE_TRACKING = 10

    CEF_CPAIT_PWA_INSTALL = 11

    CEF_CPAIT_QR_CODE_GENERATOR_DEPRECATED = 12

    CEF_CPAIT_READER_MODE_DEPRECATED = 13

    CEF_CPAIT_SAVE_AUTOFILL_ADDRESS = 14

    CEF_CPAIT_SAVE_CARD = 15

    CEF_CPAIT_SEND_TAB_TO_SELF_DEPRECATED = 16

    CEF_CPAIT_SHARING_HUB = 17

    CEF_CPAIT_SIDE_SEARCH_DEPRECATED = 18

    CEF_CPAIT_SMS_REMOTE_FETCHER = 19

    CEF_CPAIT_TRANSLATE = 20

    CEF_CPAIT_VIRTUAL_CARD_ENROLL = 21

    CEF_CPAIT_VIRTUAL_CARD_INFORMATION = 22

    CEF_CPAIT_ZOOM = 23

    CEF_CPAIT_SAVE_IBAN = 24

    CEF_CPAIT_MANDATORY_REAUTH = 25

    CEF_CPAIT_PRICE_INSIGHTS = 26

    CEF_CPAIT_READ_ANYTHING_DEPRECATED = 27

    CEF_CPAIT_PRODUCT_SPECIFICATIONS = 28

    CEF_CPAIT_LENS_OVERLAY = 29

    CEF_CPAIT_DISCOUNTS = 30

    CEF_CPAIT_OPTIMIZATION_GUIDE = 31

    CEF_CPAIT_COLLABORATION_MESSAGING = 32

    CEF_CPAIT_CHANGE_PASSWORD = 33

    CEF_CPAIT_LENS_OVERLAY_HOMEWORK = 34

    CEF_CPAIT_AI_MODE = 35

    CEF_CPAIT_READING_MODE = 36

    CEF_CPAIT_CONTEXTUAL_SIDE_PANEL = 37

    CEF_CPAIT_JS_OPTIMIZATIONS = 38

    CEF_CPAIT_RECORD_REPLAY = 39

    CEF_CPAIT_INDIGO = 40

    CEF_CPAIT_FEDERATION = 41

    CEF_CPAIT_GLIC = 42

    CEF_CPAIT_ANCHORED_CONTEXTUAL_CUE = 43

    CEF_CPAIT_WEB_AUTHN_AMBIENT_SIGNIN = 44

    CEF_CPAIT_AUTOFILL_PAYMENT = 45

    CEF_CPAIT_MULTISTEP_FILTER = 46

    CEF_CPAIT_NUM_VALUES = 47

CEF_CPAIT_BOOKMARK_STAR: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_BOOKMARK_STAR
CEF_CPAIT_CLICK_TO_CALL: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_CLICK_TO_CALL
CEF_CPAIT_COOKIE_CONTROLS: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_COOKIE_CONTROLS
CEF_CPAIT_FILE_SYSTEM_ACCESS: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_FILE_SYSTEM_ACCESS
)
CEF_CPAIT_FIND: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_FIND
CEF_CPAIT_MEMORY_SAVER: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_MEMORY_SAVER
CEF_CPAIT_INTENT_PICKER: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_INTENT_PICKER
CEF_CPAIT_LOCAL_CARD_MIGRATION: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_LOCAL_CARD_MIGRATION
)
CEF_CPAIT_MANAGE_PASSWORDS: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_MANAGE_PASSWORDS
CEF_CPAIT_PAYMENTS_OFFER_NOTIFICATION: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_PAYMENTS_OFFER_NOTIFICATION
)
CEF_CPAIT_PRICE_TRACKING: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_PRICE_TRACKING
CEF_CPAIT_PWA_INSTALL: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_PWA_INSTALL
CEF_CPAIT_QR_CODE_GENERATOR_DEPRECATED: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_QR_CODE_GENERATOR_DEPRECATED
)
CEF_CPAIT_READER_MODE_DEPRECATED: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_READER_MODE_DEPRECATED
)
CEF_CPAIT_SAVE_AUTOFILL_ADDRESS: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_SAVE_AUTOFILL_ADDRESS
)
CEF_CPAIT_SAVE_CARD: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_SAVE_CARD
CEF_CPAIT_SEND_TAB_TO_SELF_DEPRECATED: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_SEND_TAB_TO_SELF_DEPRECATED
)
CEF_CPAIT_SHARING_HUB: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_SHARING_HUB
CEF_CPAIT_SIDE_SEARCH_DEPRECATED: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_SIDE_SEARCH_DEPRECATED
)
CEF_CPAIT_SMS_REMOTE_FETCHER: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_SMS_REMOTE_FETCHER
)
CEF_CPAIT_TRANSLATE: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_TRANSLATE
CEF_CPAIT_VIRTUAL_CARD_ENROLL: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_VIRTUAL_CARD_ENROLL
)
CEF_CPAIT_VIRTUAL_CARD_INFORMATION: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_VIRTUAL_CARD_INFORMATION
)
CEF_CPAIT_ZOOM: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_ZOOM
CEF_CPAIT_SAVE_IBAN: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_SAVE_IBAN
CEF_CPAIT_MANDATORY_REAUTH: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_MANDATORY_REAUTH
CEF_CPAIT_PRICE_INSIGHTS: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_PRICE_INSIGHTS
CEF_CPAIT_READ_ANYTHING_DEPRECATED: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_READ_ANYTHING_DEPRECATED
)
CEF_CPAIT_PRODUCT_SPECIFICATIONS: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_PRODUCT_SPECIFICATIONS
)
CEF_CPAIT_LENS_OVERLAY: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_LENS_OVERLAY
CEF_CPAIT_DISCOUNTS: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_DISCOUNTS
CEF_CPAIT_OPTIMIZATION_GUIDE: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_OPTIMIZATION_GUIDE
)
CEF_CPAIT_COLLABORATION_MESSAGING: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_COLLABORATION_MESSAGING
)
CEF_CPAIT_CHANGE_PASSWORD: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_CHANGE_PASSWORD
CEF_CPAIT_LENS_OVERLAY_HOMEWORK: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_LENS_OVERLAY_HOMEWORK
)
CEF_CPAIT_AI_MODE: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_AI_MODE
CEF_CPAIT_READING_MODE: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_READING_MODE
CEF_CPAIT_CONTEXTUAL_SIDE_PANEL: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_CONTEXTUAL_SIDE_PANEL
)
CEF_CPAIT_JS_OPTIMIZATIONS: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_JS_OPTIMIZATIONS
CEF_CPAIT_RECORD_REPLAY: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_RECORD_REPLAY
CEF_CPAIT_INDIGO: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_INDIGO
CEF_CPAIT_FEDERATION: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_FEDERATION
CEF_CPAIT_GLIC: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_GLIC
CEF_CPAIT_ANCHORED_CONTEXTUAL_CUE: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_ANCHORED_CONTEXTUAL_CUE
)
CEF_CPAIT_WEB_AUTHN_AMBIENT_SIGNIN: Final = (
    cef_chrome_page_action_icon_type_t.CEF_CPAIT_WEB_AUTHN_AMBIENT_SIGNIN
)
CEF_CPAIT_AUTOFILL_PAYMENT: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_AUTOFILL_PAYMENT
CEF_CPAIT_MULTISTEP_FILTER: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_MULTISTEP_FILTER
CEF_CPAIT_NUM_VALUES: Final = cef_chrome_page_action_icon_type_t.CEF_CPAIT_NUM_VALUES

class cef_chrome_toolbar_button_type_t(enum.IntEnum):
    """
    Chrome toolbar button types. Should be kept in sync with CEF's internal
    ToolbarButtonType type.
    """

    CEF_CTBT_CAST_DEPRECATED = 0

    CEF_CTBT_DOWNLOAD_DEPRECATED = 1

    CEF_CTBT_SEND_TAB_TO_SELF_DEPRECATED = 2

    CEF_CTBT_SIDE_PANEL_DEPRECATED = 3

    CEF_CTBT_MEDIA = 4

    CEF_CTBT_TAB_SEARCH = 5

    CEF_CTBT_BATTERY_SAVER = 6

    CEF_CTBT_AVATAR = 7

    CEF_CTBT_NUM_VALUES = 8

CEF_CTBT_CAST_DEPRECATED: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_CAST_DEPRECATED
CEF_CTBT_DOWNLOAD_DEPRECATED: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_DOWNLOAD_DEPRECATED
CEF_CTBT_SEND_TAB_TO_SELF_DEPRECATED: Final = (
    cef_chrome_toolbar_button_type_t.CEF_CTBT_SEND_TAB_TO_SELF_DEPRECATED
)
CEF_CTBT_SIDE_PANEL_DEPRECATED: Final = (
    cef_chrome_toolbar_button_type_t.CEF_CTBT_SIDE_PANEL_DEPRECATED
)
CEF_CTBT_MEDIA: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_MEDIA
CEF_CTBT_TAB_SEARCH: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_TAB_SEARCH
CEF_CTBT_BATTERY_SAVER: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_BATTERY_SAVER
CEF_CTBT_AVATAR: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_AVATAR
CEF_CTBT_NUM_VALUES: Final = cef_chrome_toolbar_button_type_t.CEF_CTBT_NUM_VALUES

class cef_media_access_permission_types_t(enum.IntFlag):
    """
    Media access permissions used by OnRequestMediaAccessPermission.
    """

    CEF_MEDIA_PERMISSION_NONE = 0
    """
    No permission.
    """

    CEF_MEDIA_PERMISSION_DEVICE_AUDIO_CAPTURE = 1
    """
    Device audio capture permission.
    """

    CEF_MEDIA_PERMISSION_DEVICE_VIDEO_CAPTURE = 2
    """
    Device video capture permission.
    """

    CEF_MEDIA_PERMISSION_DESKTOP_AUDIO_CAPTURE = 4
    """
    Desktop audio capture permission.
    """

    CEF_MEDIA_PERMISSION_DESKTOP_VIDEO_CAPTURE = 8
    """
    Desktop video capture permission.
    """

CEF_MEDIA_PERMISSION_NONE: Final = cef_media_access_permission_types_t.CEF_MEDIA_PERMISSION_NONE
CEF_MEDIA_PERMISSION_DEVICE_AUDIO_CAPTURE: Final = (
    cef_media_access_permission_types_t.CEF_MEDIA_PERMISSION_DEVICE_AUDIO_CAPTURE
)
CEF_MEDIA_PERMISSION_DEVICE_VIDEO_CAPTURE: Final = (
    cef_media_access_permission_types_t.CEF_MEDIA_PERMISSION_DEVICE_VIDEO_CAPTURE
)
CEF_MEDIA_PERMISSION_DESKTOP_AUDIO_CAPTURE: Final = (
    cef_media_access_permission_types_t.CEF_MEDIA_PERMISSION_DESKTOP_AUDIO_CAPTURE
)
CEF_MEDIA_PERMISSION_DESKTOP_VIDEO_CAPTURE: Final = (
    cef_media_access_permission_types_t.CEF_MEDIA_PERMISSION_DESKTOP_VIDEO_CAPTURE
)

class cef_permission_request_types_t(enum.IntFlag):
    """
    Permission types used with OnShowPermissionPrompt. Some types are
    platform-specific or only supported with Chrome style. Should be kept
    in sync with Chromium's permissions::RequestType type.
    """

    CEF_PERMISSION_TYPE_NONE = 0

    CEF_PERMISSION_TYPE_AR_SESSION = 1

    CEF_PERMISSION_TYPE_CAMERA_PAN_TILT_ZOOM = 2

    CEF_PERMISSION_TYPE_CAMERA_STREAM = 4

    CEF_PERMISSION_TYPE_CAPTURED_SURFACE_CONTROL = 8

    CEF_PERMISSION_TYPE_CLIPBOARD = 16

    CEF_PERMISSION_TYPE_TOP_LEVEL_STORAGE_ACCESS = 32

    CEF_PERMISSION_TYPE_DISK_QUOTA = 64

    CEF_PERMISSION_TYPE_LOCAL_FONTS = 128

    CEF_PERMISSION_TYPE_GEOLOCATION = 0x100

    CEF_PERMISSION_TYPE_HAND_TRACKING = 0x200

    CEF_PERMISSION_TYPE_IDENTITY_PROVIDER = 0x400

    CEF_PERMISSION_TYPE_IDLE_DETECTION = 0x800

    CEF_PERMISSION_TYPE_MIC_STREAM = 0x1000

    CEF_PERMISSION_TYPE_MIDI_SYSEX = 0x2000

    CEF_PERMISSION_TYPE_MULTIPLE_DOWNLOADS = 0x4000

    CEF_PERMISSION_TYPE_NOTIFICATIONS = 0x8000

    CEF_PERMISSION_TYPE_KEYBOARD_LOCK = 0x10000

    CEF_PERMISSION_TYPE_POINTER_LOCK = 0x20000

    CEF_PERMISSION_TYPE_PROTECTED_MEDIA_IDENTIFIER = 0x40000

    CEF_PERMISSION_TYPE_REGISTER_PROTOCOL_HANDLER = 0x80000

    CEF_PERMISSION_TYPE_STORAGE_ACCESS = 0x100000

    CEF_PERMISSION_TYPE_VR_SESSION = 0x200000

    CEF_PERMISSION_TYPE_WEB_APP_INSTALLATION = 0x400000

    CEF_PERMISSION_TYPE_WINDOW_MANAGEMENT = 0x800000

    CEF_PERMISSION_TYPE_FILE_SYSTEM_ACCESS = 0x1000000

    CEF_PERMISSION_TYPE_LOCAL_NETWORK_ACCESS_DEPRECATED = 0x2000000

    CEF_PERMISSION_TYPE_LOCAL_NETWORK = 0x4000000

    CEF_PERMISSION_TYPE_LOOPBACK_NETWORK = 0x8000000

    CEF_PERMISSION_TYPE_SENSORS = 0x10000000

CEF_PERMISSION_TYPE_NONE: Final = cef_permission_request_types_t.CEF_PERMISSION_TYPE_NONE
CEF_PERMISSION_TYPE_AR_SESSION: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_AR_SESSION
)
CEF_PERMISSION_TYPE_CAMERA_PAN_TILT_ZOOM: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_CAMERA_PAN_TILT_ZOOM
)
CEF_PERMISSION_TYPE_CAMERA_STREAM: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_CAMERA_STREAM
)
CEF_PERMISSION_TYPE_CAPTURED_SURFACE_CONTROL: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_CAPTURED_SURFACE_CONTROL
)
CEF_PERMISSION_TYPE_CLIPBOARD: Final = cef_permission_request_types_t.CEF_PERMISSION_TYPE_CLIPBOARD
CEF_PERMISSION_TYPE_TOP_LEVEL_STORAGE_ACCESS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_TOP_LEVEL_STORAGE_ACCESS
)
CEF_PERMISSION_TYPE_DISK_QUOTA: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_DISK_QUOTA
)
CEF_PERMISSION_TYPE_LOCAL_FONTS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_LOCAL_FONTS
)
CEF_PERMISSION_TYPE_GEOLOCATION: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_GEOLOCATION
)
CEF_PERMISSION_TYPE_HAND_TRACKING: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_HAND_TRACKING
)
CEF_PERMISSION_TYPE_IDENTITY_PROVIDER: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_IDENTITY_PROVIDER
)
CEF_PERMISSION_TYPE_IDLE_DETECTION: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_IDLE_DETECTION
)
CEF_PERMISSION_TYPE_MIC_STREAM: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_MIC_STREAM
)
CEF_PERMISSION_TYPE_MIDI_SYSEX: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_MIDI_SYSEX
)
CEF_PERMISSION_TYPE_MULTIPLE_DOWNLOADS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_MULTIPLE_DOWNLOADS
)
CEF_PERMISSION_TYPE_NOTIFICATIONS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_NOTIFICATIONS
)
CEF_PERMISSION_TYPE_KEYBOARD_LOCK: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_KEYBOARD_LOCK
)
CEF_PERMISSION_TYPE_POINTER_LOCK: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_POINTER_LOCK
)
CEF_PERMISSION_TYPE_PROTECTED_MEDIA_IDENTIFIER: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_PROTECTED_MEDIA_IDENTIFIER
)
CEF_PERMISSION_TYPE_REGISTER_PROTOCOL_HANDLER: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_REGISTER_PROTOCOL_HANDLER
)
CEF_PERMISSION_TYPE_STORAGE_ACCESS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_STORAGE_ACCESS
)
CEF_PERMISSION_TYPE_VR_SESSION: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_VR_SESSION
)
CEF_PERMISSION_TYPE_WEB_APP_INSTALLATION: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_WEB_APP_INSTALLATION
)
CEF_PERMISSION_TYPE_WINDOW_MANAGEMENT: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_WINDOW_MANAGEMENT
)
CEF_PERMISSION_TYPE_FILE_SYSTEM_ACCESS: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_FILE_SYSTEM_ACCESS
)
CEF_PERMISSION_TYPE_LOCAL_NETWORK_ACCESS_DEPRECATED: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_LOCAL_NETWORK_ACCESS_DEPRECATED
)
CEF_PERMISSION_TYPE_LOCAL_NETWORK: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_LOCAL_NETWORK
)
CEF_PERMISSION_TYPE_LOOPBACK_NETWORK: Final = (
    cef_permission_request_types_t.CEF_PERMISSION_TYPE_LOOPBACK_NETWORK
)
CEF_PERMISSION_TYPE_SENSORS: Final = cef_permission_request_types_t.CEF_PERMISSION_TYPE_SENSORS

class cef_permission_request_result_t(enum.IntEnum):
    """
    Permission request results.
    """

    CEF_PERMISSION_RESULT_ACCEPT = 0
    """
    Accept the permission request as an explicit user action.
    """

    CEF_PERMISSION_RESULT_DENY = 1
    """
    Deny the permission request as an explicit user action.
    """

    CEF_PERMISSION_RESULT_DISMISS = 2
    """
    Dismiss the permission request as an explicit user action.
    """

    CEF_PERMISSION_RESULT_IGNORE = 3
    """
    Ignore the permission request. If the prompt remains unhandled (e.g.
    OnShowPermissionPrompt returns false and there is no default permissions
    UI) then any related promises may remain unresolved.
    """

    CEF_PERMISSION_RESULT_NUM_VALUES = 4

CEF_PERMISSION_RESULT_ACCEPT: Final = cef_permission_request_result_t.CEF_PERMISSION_RESULT_ACCEPT
CEF_PERMISSION_RESULT_DENY: Final = cef_permission_request_result_t.CEF_PERMISSION_RESULT_DENY
CEF_PERMISSION_RESULT_DISMISS: Final = cef_permission_request_result_t.CEF_PERMISSION_RESULT_DISMISS
CEF_PERMISSION_RESULT_IGNORE: Final = cef_permission_request_result_t.CEF_PERMISSION_RESULT_IGNORE
CEF_PERMISSION_RESULT_NUM_VALUES: Final = (
    cef_permission_request_result_t.CEF_PERMISSION_RESULT_NUM_VALUES
)

class cef_zoom_command_t(enum.IntEnum):
    """
    Specifies the zoom commands supported by CefBrowserHost::Zoom.
    """

    CEF_ZOOM_COMMAND_OUT = 0

    CEF_ZOOM_COMMAND_RESET = 1

    CEF_ZOOM_COMMAND_IN = 2

CEF_ZOOM_COMMAND_OUT: Final = cef_zoom_command_t.CEF_ZOOM_COMMAND_OUT
CEF_ZOOM_COMMAND_RESET: Final = cef_zoom_command_t.CEF_ZOOM_COMMAND_RESET
CEF_ZOOM_COMMAND_IN: Final = cef_zoom_command_t.CEF_ZOOM_COMMAND_IN

class cef_media_route_create_result_t(enum.IntEnum):
    """
    Result codes for CefMediaRouter::CreateRoute. Should be kept in sync with
    Chromium's media_router::mojom::RouteRequestResultCode type.
    """

    CEF_MRCR_UNKNOWN_ERROR = 0

    CEF_MRCR_OK = 1

    CEF_MRCR_TIMED_OUT = 2

    CEF_MRCR_ROUTE_NOT_FOUND = 3

    CEF_MRCR_SINK_NOT_FOUND = 4

    CEF_MRCR_INVALID_ORIGIN = 5

    CEF_MRCR_OFF_THE_RECORD_MISMATCH_DEPRECATED = 6

    CEF_MRCR_NO_SUPPORTED_PROVIDER = 7

    CEF_MRCR_CANCELLED = 8

    CEF_MRCR_ROUTE_ALREADY_EXISTS = 9

    CEF_MRCR_DESKTOP_PICKER_FAILED = 10

    CEF_MRCR_ROUTE_ALREADY_TERMINATED = 11

    CEF_MRCR_REDUNDANT_REQUEST = 12

    CEF_MRCR_USER_NOT_ALLOWED = 13

    CEF_MRCR_NOTIFICATION_DISABLED = 14

    CEF_MRCR_NUM_VALUES = 15

CEF_MRCR_UNKNOWN_ERROR: Final = cef_media_route_create_result_t.CEF_MRCR_UNKNOWN_ERROR
CEF_MRCR_OK: Final = cef_media_route_create_result_t.CEF_MRCR_OK
CEF_MRCR_TIMED_OUT: Final = cef_media_route_create_result_t.CEF_MRCR_TIMED_OUT
CEF_MRCR_ROUTE_NOT_FOUND: Final = cef_media_route_create_result_t.CEF_MRCR_ROUTE_NOT_FOUND
CEF_MRCR_SINK_NOT_FOUND: Final = cef_media_route_create_result_t.CEF_MRCR_SINK_NOT_FOUND
CEF_MRCR_INVALID_ORIGIN: Final = cef_media_route_create_result_t.CEF_MRCR_INVALID_ORIGIN
CEF_MRCR_OFF_THE_RECORD_MISMATCH_DEPRECATED: Final = (
    cef_media_route_create_result_t.CEF_MRCR_OFF_THE_RECORD_MISMATCH_DEPRECATED
)
CEF_MRCR_NO_SUPPORTED_PROVIDER: Final = cef_media_route_create_result_t.CEF_MRCR_NO_SUPPORTED_PROVIDER
CEF_MRCR_CANCELLED: Final = cef_media_route_create_result_t.CEF_MRCR_CANCELLED
CEF_MRCR_ROUTE_ALREADY_EXISTS: Final = cef_media_route_create_result_t.CEF_MRCR_ROUTE_ALREADY_EXISTS
CEF_MRCR_DESKTOP_PICKER_FAILED: Final = cef_media_route_create_result_t.CEF_MRCR_DESKTOP_PICKER_FAILED
CEF_MRCR_ROUTE_ALREADY_TERMINATED: Final = cef_media_route_create_result_t.CEF_MRCR_ROUTE_ALREADY_TERMINATED
CEF_MRCR_REDUNDANT_REQUEST: Final = cef_media_route_create_result_t.CEF_MRCR_REDUNDANT_REQUEST
CEF_MRCR_USER_NOT_ALLOWED: Final = cef_media_route_create_result_t.CEF_MRCR_USER_NOT_ALLOWED
CEF_MRCR_NOTIFICATION_DISABLED: Final = cef_media_route_create_result_t.CEF_MRCR_NOTIFICATION_DISABLED
CEF_MRCR_NUM_VALUES: Final = cef_media_route_create_result_t.CEF_MRCR_NUM_VALUES

class cef_media_route_connection_state_t(enum.IntEnum):
    """
    Connection state for a MediaRoute object. Should be kept in sync with
    Chromium's blink::mojom::PresentationConnectionState type.
    """

    CEF_MRCS_UNKNOWN = -1

    CEF_MRCS_CONNECTING = 0

    CEF_MRCS_CONNECTED = 1

    CEF_MRCS_CLOSED = 2

    CEF_MRCS_TERMINATED = 3

    CEF_MRCS_NUM_VALUES = 4

CEF_MRCS_UNKNOWN: Final = cef_media_route_connection_state_t.CEF_MRCS_UNKNOWN
CEF_MRCS_CONNECTING: Final = cef_media_route_connection_state_t.CEF_MRCS_CONNECTING
CEF_MRCS_CONNECTED: Final = cef_media_route_connection_state_t.CEF_MRCS_CONNECTED
CEF_MRCS_CLOSED: Final = cef_media_route_connection_state_t.CEF_MRCS_CLOSED
CEF_MRCS_TERMINATED: Final = cef_media_route_connection_state_t.CEF_MRCS_TERMINATED
CEF_MRCS_NUM_VALUES: Final = cef_media_route_connection_state_t.CEF_MRCS_NUM_VALUES

class cef_media_sink_icon_type_t(enum.IntEnum):
    """
    Icon types for a MediaSink object. Should be kept in sync with Chromium's
    media_router::SinkIconType type.
    """

    CEF_MSIT_CAST = 0

    CEF_MSIT_CAST_AUDIO_GROUP = 1

    CEF_MSIT_CAST_AUDIO = 2

    CEF_MSIT_MEETING = 3

    CEF_MSIT_HANGOUT = 4

    CEF_MSIT_EDUCATION = 5

    CEF_MSIT_WIRED_DISPLAY = 6

    CEF_MSIT_GENERIC = 7

    CEF_MSIT_NUM_VALUES = 8

CEF_MSIT_CAST: Final = cef_media_sink_icon_type_t.CEF_MSIT_CAST
CEF_MSIT_CAST_AUDIO_GROUP: Final = cef_media_sink_icon_type_t.CEF_MSIT_CAST_AUDIO_GROUP
CEF_MSIT_CAST_AUDIO: Final = cef_media_sink_icon_type_t.CEF_MSIT_CAST_AUDIO
CEF_MSIT_MEETING: Final = cef_media_sink_icon_type_t.CEF_MSIT_MEETING
CEF_MSIT_HANGOUT: Final = cef_media_sink_icon_type_t.CEF_MSIT_HANGOUT
CEF_MSIT_EDUCATION: Final = cef_media_sink_icon_type_t.CEF_MSIT_EDUCATION
CEF_MSIT_WIRED_DISPLAY: Final = cef_media_sink_icon_type_t.CEF_MSIT_WIRED_DISPLAY
CEF_MSIT_GENERIC: Final = cef_media_sink_icon_type_t.CEF_MSIT_GENERIC
CEF_MSIT_NUM_VALUES: Final = cef_media_sink_icon_type_t.CEF_MSIT_NUM_VALUES

class cef_channel_layout_t(enum.IntEnum):
    """
    Enumerates the various representations of the ordering of audio channels.
    Must be kept synchronized with media::ChannelLayout from Chromium.
    See media\\base\\channel_layout.h
    """

    CEF_CHANNEL_LAYOUT_NONE = 0

    CEF_CHANNEL_LAYOUT_UNSUPPORTED = 1

    CEF_CHANNEL_LAYOUT_MONO = 2
    """
    Front C
    """

    CEF_CHANNEL_LAYOUT_STEREO = 3
    """
    Front L, Front R
    """

    CEF_CHANNEL_LAYOUT_2_1 = 4
    """
    Front L, Front R, Back C
    """

    CEF_CHANNEL_LAYOUT_SURROUND = 5
    """
    Front L, Front R, Front C
    """

    CEF_CHANNEL_LAYOUT_4_0 = 6
    """
    Front L, Front R, Front C, Back C
    """

    CEF_CHANNEL_LAYOUT_2_2 = 7
    """
    Front L, Front R, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_QUAD = 8
    """
    Front L, Front R, Back L, Back R
    """

    CEF_CHANNEL_LAYOUT_5_0 = 9
    """
    Front L, Front R, Front C, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_5_1 = 10
    """
    Front L, Front R, Front C, LFE, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_5_0_BACK = 11
    """
    Front L, Front R, Front C, Back L, Back R
    """

    CEF_CHANNEL_LAYOUT_5_1_BACK = 12
    """
    Front L, Front R, Front C, LFE, Back L, Back R
    """

    CEF_CHANNEL_LAYOUT_7_0 = 13
    """
    Front L, Front R, Front C, Back L, Back R, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_7_1 = 14
    """
    Front L, Front R, Front C, LFE, Back L, Back R, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_7_1_WIDE = 15
    """
    Front L, Front R, Front C, LFE, Front LofC, Front RofC, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_STEREO_DOWNMIX = 16
    """
    Front L, Front R
    """

    CEF_CHANNEL_LAYOUT_2POINT1 = 17
    """
    Front L, Front R, LFE
    """

    CEF_CHANNEL_LAYOUT_3_1 = 18
    """
    Front L, Front R, Front C, LFE
    """

    CEF_CHANNEL_LAYOUT_4_1 = 19
    """
    Front L, Front R, Front C, LFE, Back C
    """

    CEF_CHANNEL_LAYOUT_6_0 = 20
    """
    Front L, Front R, Front C, Back C, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_6_0_FRONT = 21
    """
    Front L, Front R, Front LofC, Front RofC, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_HEXAGONAL = 22
    """
    Front L, Front R, Front C, Back L, Back R, Back C
    """

    CEF_CHANNEL_LAYOUT_6_1 = 23
    """
    Front L, Front R, Front C, LFE, Back C, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_6_1_BACK = 24
    """
    Front L, Front R, Front C, LFE, Back L, Back R, Back C
    """

    CEF_CHANNEL_LAYOUT_6_1_FRONT = 25
    """
    Front L, Front R, LFE, Front LofC, Front RofC, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_7_0_FRONT = 26
    """
    Front L, Front R, Front C, Front LofC, Front RofC, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_7_1_WIDE_BACK = 27
    """
    Front L, Front R, Front C, LFE, Back L, Back R, Front LofC, Front RofC
    """

    CEF_CHANNEL_LAYOUT_OCTAGONAL = 28
    """
    Front L, Front R, Front C, Back L, Back R, Back C, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_DISCRETE = 29
    """
    Channels are not explicitly mapped to speakers.
    """

    CEF_CHANNEL_LAYOUT_STEREO_AND_KEYBOARD_MIC = 30
    """
    Deprecated, but keeping the enum value for UMA consistency.
    Front L, Front R, Front C. Front C contains the keyboard mic audio. This
    layout is only intended for input for WebRTC. The Front C channel
    is stripped away in the WebRTC audio input pipeline and never seen outside
    of that.
    """

    CEF_CHANNEL_LAYOUT_4_1_QUAD_SIDE = 31
    """
    Front L, Front R, LFE, Side L, Side R
    """

    CEF_CHANNEL_LAYOUT_BITSTREAM = 32
    """
    Actual channel layout is specified in the bitstream and the actual channel
    count is unknown at Chromium media pipeline level (useful for audio
    pass-through mode).
    """

    CEF_CHANNEL_LAYOUT_5_1_4_DOWNMIX = 33
    """
    Front L, Front R, Front C, LFE, Side L, Side R,
    Front Height L, Front Height R, Rear Height L, Rear Height R
    Will be represented as six channels (5.1) due to eight channel limit
    kMaxConcurrentChannels
    """

    CEF_CHANNEL_LAYOUT_1_1 = 34
    """
    Front C, LFE
    """

    CEF_CHANNEL_LAYOUT_3_1_BACK = 35
    """
    Front L, Front R, LFE, Back C
    """

    CEF_CHANNEL_LAYOUT_5_1_4 = 36
    """
    Front L, Front R, Front C, LFE, Side L, Side R,
    Top Front L, Top Front R, Top Back L, Top Back R
    """

    CEF_CHANNEL_LAYOUT_7_1_4 = 37
    """
    Front L, Front R, Front C, LFE, Back L, Back R, Side L, Side R,
    Top Front L, Top Front R, Top Back L, Top Back R
    """

CEF_CHANNEL_LAYOUT_NONE: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_NONE
CEF_CHANNEL_LAYOUT_UNSUPPORTED: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_UNSUPPORTED
CEF_CHANNEL_LAYOUT_MONO: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_MONO
CEF_CHANNEL_LAYOUT_STEREO: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_STEREO
CEF_CHANNEL_LAYOUT_2_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_2_1
CEF_CHANNEL_LAYOUT_SURROUND: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_SURROUND
CEF_CHANNEL_LAYOUT_4_0: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_4_0
CEF_CHANNEL_LAYOUT_2_2: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_2_2
CEF_CHANNEL_LAYOUT_QUAD: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_QUAD
CEF_CHANNEL_LAYOUT_5_0: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_0
CEF_CHANNEL_LAYOUT_5_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_1
CEF_CHANNEL_LAYOUT_5_0_BACK: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_0_BACK
CEF_CHANNEL_LAYOUT_5_1_BACK: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_1_BACK
CEF_CHANNEL_LAYOUT_7_0: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_0
CEF_CHANNEL_LAYOUT_7_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_1
CEF_CHANNEL_LAYOUT_7_1_WIDE: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_1_WIDE
CEF_CHANNEL_LAYOUT_STEREO_DOWNMIX: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_STEREO_DOWNMIX
CEF_CHANNEL_LAYOUT_2POINT1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_2POINT1
CEF_CHANNEL_LAYOUT_3_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_3_1
CEF_CHANNEL_LAYOUT_4_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_4_1
CEF_CHANNEL_LAYOUT_6_0: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_6_0
CEF_CHANNEL_LAYOUT_6_0_FRONT: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_6_0_FRONT
CEF_CHANNEL_LAYOUT_HEXAGONAL: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_HEXAGONAL
CEF_CHANNEL_LAYOUT_6_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_6_1
CEF_CHANNEL_LAYOUT_6_1_BACK: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_6_1_BACK
CEF_CHANNEL_LAYOUT_6_1_FRONT: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_6_1_FRONT
CEF_CHANNEL_LAYOUT_7_0_FRONT: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_0_FRONT
CEF_CHANNEL_LAYOUT_7_1_WIDE_BACK: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_1_WIDE_BACK
CEF_CHANNEL_LAYOUT_OCTAGONAL: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_OCTAGONAL
CEF_CHANNEL_LAYOUT_DISCRETE: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_DISCRETE
CEF_CHANNEL_LAYOUT_STEREO_AND_KEYBOARD_MIC: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_STEREO_AND_KEYBOARD_MIC
CEF_CHANNEL_LAYOUT_4_1_QUAD_SIDE: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_4_1_QUAD_SIDE
CEF_CHANNEL_LAYOUT_BITSTREAM: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_BITSTREAM
CEF_CHANNEL_LAYOUT_5_1_4_DOWNMIX: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_1_4_DOWNMIX
CEF_CHANNEL_LAYOUT_1_1: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_1_1
CEF_CHANNEL_LAYOUT_3_1_BACK: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_3_1_BACK
CEF_CHANNEL_LAYOUT_5_1_4: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_5_1_4
CEF_CHANNEL_LAYOUT_7_1_4: Final = cef_channel_layout_t.CEF_CHANNEL_LAYOUT_7_1_4

class cef_path_key_t(enum.IntEnum):
    """
    Path key values.
    """

    PK_DIR_CURRENT = 0
    """
    Current directory.
    """

    PK_DIR_EXE = 1
    """
    Directory containing PK_FILE_EXE.
    """

    PK_DIR_MODULE = 2
    """
    Directory containing PK_FILE_MODULE.
    """

    PK_DIR_TEMP = 3
    """
    Temporary directory.
    """

    PK_FILE_EXE = 4
    """
    Path and filename of the current executable.
    """

    PK_FILE_MODULE = 5
    """
    Path and filename of the module containing the CEF code (usually the
    libcef module).
    """

    PK_LOCAL_APP_DATA = 6
    """
    "Local Settings\\Application Data" directory under the user profile
    directory on Windows.
    """

    PK_USER_DATA = 7
    """
    "Application Data" directory under the user profile directory on Windows
    and "~/Library/Application Support" directory on MacOS.
    """

    PK_DIR_RESOURCES = 8
    """
    Directory containing application resources. Can be configured via
    CefSettings.resources_dir_path.
    """

    PK_NUM_VALUES = 9

PK_DIR_CURRENT: Final = cef_path_key_t.PK_DIR_CURRENT
PK_DIR_EXE: Final = cef_path_key_t.PK_DIR_EXE
PK_DIR_MODULE: Final = cef_path_key_t.PK_DIR_MODULE
PK_DIR_TEMP: Final = cef_path_key_t.PK_DIR_TEMP
PK_FILE_EXE: Final = cef_path_key_t.PK_FILE_EXE
PK_FILE_MODULE: Final = cef_path_key_t.PK_FILE_MODULE
PK_LOCAL_APP_DATA: Final = cef_path_key_t.PK_LOCAL_APP_DATA
PK_USER_DATA: Final = cef_path_key_t.PK_USER_DATA
PK_DIR_RESOURCES: Final = cef_path_key_t.PK_DIR_RESOURCES
PK_NUM_VALUES: Final = cef_path_key_t.PK_NUM_VALUES

class cef_text_style_t(enum.IntEnum):
    """
    Text style types. Should be kepy in sync with gfx::TextStyle.
    """

    CEF_TEXT_STYLE_BOLD = 0

    CEF_TEXT_STYLE_ITALIC = 1

    CEF_TEXT_STYLE_STRIKE = 2

    CEF_TEXT_STYLE_DIAGONAL_STRIKE = 3

    CEF_TEXT_STYLE_UNDERLINE = 4

    CEF_TEXT_STYLE_NUM_VALUES = 5

CEF_TEXT_STYLE_BOLD: Final = cef_text_style_t.CEF_TEXT_STYLE_BOLD
CEF_TEXT_STYLE_ITALIC: Final = cef_text_style_t.CEF_TEXT_STYLE_ITALIC
CEF_TEXT_STYLE_STRIKE: Final = cef_text_style_t.CEF_TEXT_STYLE_STRIKE
CEF_TEXT_STYLE_DIAGONAL_STRIKE: Final = cef_text_style_t.CEF_TEXT_STYLE_DIAGONAL_STRIKE
CEF_TEXT_STYLE_UNDERLINE: Final = cef_text_style_t.CEF_TEXT_STYLE_UNDERLINE
CEF_TEXT_STYLE_NUM_VALUES: Final = cef_text_style_t.CEF_TEXT_STYLE_NUM_VALUES

class cef_text_field_commands_t(enum.IntEnum):
    """
    Represents commands available to TextField. Should be kept in sync with
    Chromium's views::TextField::MenuCommands type.
    """

    CEF_TFC_UNKNOWN = 0

    CEF_TFC_CUT = 1

    CEF_TFC_COPY = 2

    CEF_TFC_PASTE = 3

    CEF_TFC_SELECT_ALL = 4

    CEF_TFC_SELECT_WORD = 5

    CEF_TFC_UNDO = 6

    CEF_TFC_DELETE = 7

    CEF_TFC_NUM_VALUES = 8

CEF_TFC_UNKNOWN: Final = cef_text_field_commands_t.CEF_TFC_UNKNOWN
CEF_TFC_CUT: Final = cef_text_field_commands_t.CEF_TFC_CUT
CEF_TFC_COPY: Final = cef_text_field_commands_t.CEF_TFC_COPY
CEF_TFC_PASTE: Final = cef_text_field_commands_t.CEF_TFC_PASTE
CEF_TFC_SELECT_ALL: Final = cef_text_field_commands_t.CEF_TFC_SELECT_ALL
CEF_TFC_SELECT_WORD: Final = cef_text_field_commands_t.CEF_TFC_SELECT_WORD
CEF_TFC_UNDO: Final = cef_text_field_commands_t.CEF_TFC_UNDO
CEF_TFC_DELETE: Final = cef_text_field_commands_t.CEF_TFC_DELETE
CEF_TFC_NUM_VALUES: Final = cef_text_field_commands_t.CEF_TFC_NUM_VALUES

class cef_color_model_t(enum.IntEnum):
    """
    Print job color mode values.
    """

    COLOR_MODEL_UNKNOWN = 0

    COLOR_MODEL_GRAY = 1

    COLOR_MODEL_COLOR = 2

    COLOR_MODEL_CMYK = 3

    COLOR_MODEL_CMY = 4

    COLOR_MODEL_KCMY = 5

    COLOR_MODEL_CMY_K = 6

    COLOR_MODEL_BLACK = 7

    COLOR_MODEL_GRAYSCALE = 8

    COLOR_MODEL_RGB = 9

    COLOR_MODEL_RGB16 = 10

    COLOR_MODEL_RGBA = 11

    COLOR_MODEL_COLORMODE_COLOR = 12

    COLOR_MODEL_COLORMODE_MONOCHROME = 13

    COLOR_MODEL_HP_COLOR_COLOR = 14

    COLOR_MODEL_HP_COLOR_BLACK = 15

    COLOR_MODEL_PRINTOUTMODE_NORMAL = 16

    COLOR_MODEL_PRINTOUTMODE_NORMAL_GRAY = 17

    COLOR_MODEL_PROCESSCOLORMODEL_CMYK = 18

    COLOR_MODEL_PROCESSCOLORMODEL_GREYSCALE = 19

    COLOR_MODEL_PROCESSCOLORMODEL_RGB = 20

    COLOR_MODEL_NUM_VALUES = 21

COLOR_MODEL_UNKNOWN: Final = cef_color_model_t.COLOR_MODEL_UNKNOWN
COLOR_MODEL_GRAY: Final = cef_color_model_t.COLOR_MODEL_GRAY
COLOR_MODEL_COLOR: Final = cef_color_model_t.COLOR_MODEL_COLOR
COLOR_MODEL_CMYK: Final = cef_color_model_t.COLOR_MODEL_CMYK
COLOR_MODEL_CMY: Final = cef_color_model_t.COLOR_MODEL_CMY
COLOR_MODEL_KCMY: Final = cef_color_model_t.COLOR_MODEL_KCMY
COLOR_MODEL_CMY_K: Final = cef_color_model_t.COLOR_MODEL_CMY_K
COLOR_MODEL_BLACK: Final = cef_color_model_t.COLOR_MODEL_BLACK
COLOR_MODEL_GRAYSCALE: Final = cef_color_model_t.COLOR_MODEL_GRAYSCALE
COLOR_MODEL_RGB: Final = cef_color_model_t.COLOR_MODEL_RGB
COLOR_MODEL_RGB16: Final = cef_color_model_t.COLOR_MODEL_RGB16
COLOR_MODEL_RGBA: Final = cef_color_model_t.COLOR_MODEL_RGBA
COLOR_MODEL_COLORMODE_COLOR: Final = cef_color_model_t.COLOR_MODEL_COLORMODE_COLOR
COLOR_MODEL_COLORMODE_MONOCHROME: Final = cef_color_model_t.COLOR_MODEL_COLORMODE_MONOCHROME
COLOR_MODEL_HP_COLOR_COLOR: Final = cef_color_model_t.COLOR_MODEL_HP_COLOR_COLOR
COLOR_MODEL_HP_COLOR_BLACK: Final = cef_color_model_t.COLOR_MODEL_HP_COLOR_BLACK
COLOR_MODEL_PRINTOUTMODE_NORMAL: Final = cef_color_model_t.COLOR_MODEL_PRINTOUTMODE_NORMAL
COLOR_MODEL_PRINTOUTMODE_NORMAL_GRAY: Final = cef_color_model_t.COLOR_MODEL_PRINTOUTMODE_NORMAL_GRAY
COLOR_MODEL_PROCESSCOLORMODEL_CMYK: Final = cef_color_model_t.COLOR_MODEL_PROCESSCOLORMODEL_CMYK
COLOR_MODEL_PROCESSCOLORMODEL_GREYSCALE: Final = cef_color_model_t.COLOR_MODEL_PROCESSCOLORMODEL_GREYSCALE
COLOR_MODEL_PROCESSCOLORMODEL_RGB: Final = cef_color_model_t.COLOR_MODEL_PROCESSCOLORMODEL_RGB
COLOR_MODEL_NUM_VALUES: Final = cef_color_model_t.COLOR_MODEL_NUM_VALUES

class cef_duplex_mode_t(enum.IntEnum):
    """
    Print job duplex mode values.
    """

    DUPLEX_MODE_SIMPLEX = 0

    DUPLEX_MODE_LONG_EDGE = 1

    DUPLEX_MODE_SHORT_EDGE = 2

    DUPLEX_MODE_NUM_VALUES = 3

DUPLEX_MODE_SIMPLEX: Final = cef_duplex_mode_t.DUPLEX_MODE_SIMPLEX
DUPLEX_MODE_LONG_EDGE: Final = cef_duplex_mode_t.DUPLEX_MODE_LONG_EDGE
DUPLEX_MODE_SHORT_EDGE: Final = cef_duplex_mode_t.DUPLEX_MODE_SHORT_EDGE
DUPLEX_MODE_NUM_VALUES: Final = cef_duplex_mode_t.DUPLEX_MODE_NUM_VALUES

class cef_axis_alignment_t(enum.IntEnum):
    """
    Specifies where along the axis the CefBoxLayout child views should be laid
    out. Should be kept in sync with Chromium's views::LayoutAlignment type.
    """

    CEF_AXIS_ALIGNMENT_START = 0
    """
    Child views will be left/top-aligned.
    """

    CEF_AXIS_ALIGNMENT_CENTER = 1
    """
    Child views will be center-aligned.
    """

    CEF_AXIS_ALIGNMENT_END = 2
    """
    Child views will be right/bottom-aligned.
    """

    CEF_AXIS_ALIGNMENT_STRETCH = 3
    """
    Child views will be stretched to fit.
    """

    CEF_AXIS_ALIGNMENT_NUM_VALUES = 4

CEF_AXIS_ALIGNMENT_START: Final = cef_axis_alignment_t.CEF_AXIS_ALIGNMENT_START
CEF_AXIS_ALIGNMENT_CENTER: Final = cef_axis_alignment_t.CEF_AXIS_ALIGNMENT_CENTER
CEF_AXIS_ALIGNMENT_END: Final = cef_axis_alignment_t.CEF_AXIS_ALIGNMENT_END
CEF_AXIS_ALIGNMENT_STRETCH: Final = cef_axis_alignment_t.CEF_AXIS_ALIGNMENT_STRETCH
CEF_AXIS_ALIGNMENT_NUM_VALUES: Final = cef_axis_alignment_t.CEF_AXIS_ALIGNMENT_NUM_VALUES

class cef_button_state_t(enum.IntEnum):
    """
    Specifies the button display state.
    """

    CEF_BUTTON_STATE_NORMAL = 0

    CEF_BUTTON_STATE_HOVERED = 1

    CEF_BUTTON_STATE_PRESSED = 2

    CEF_BUTTON_STATE_DISABLED = 3

    CEF_BUTTON_STATE_NUM_VALUES = 4

CEF_BUTTON_STATE_NORMAL: Final = cef_button_state_t.CEF_BUTTON_STATE_NORMAL
CEF_BUTTON_STATE_HOVERED: Final = cef_button_state_t.CEF_BUTTON_STATE_HOVERED
CEF_BUTTON_STATE_PRESSED: Final = cef_button_state_t.CEF_BUTTON_STATE_PRESSED
CEF_BUTTON_STATE_DISABLED: Final = cef_button_state_t.CEF_BUTTON_STATE_DISABLED
CEF_BUTTON_STATE_NUM_VALUES: Final = cef_button_state_t.CEF_BUTTON_STATE_NUM_VALUES

class cef_horizontal_alignment_t(enum.IntEnum):
    """
    Specifies the horizontal text alignment mode.
    """

    CEF_HORIZONTAL_ALIGNMENT_LEFT = 0
    """
    Align the text's left edge with that of its display area.
    """

    CEF_HORIZONTAL_ALIGNMENT_CENTER = 1
    """
    Align the text's center with that of its display area.
    """

    CEF_HORIZONTAL_ALIGNMENT_RIGHT = 2
    """
    Align the text's right edge with that of its display area.
    """

CEF_HORIZONTAL_ALIGNMENT_LEFT: Final = cef_horizontal_alignment_t.CEF_HORIZONTAL_ALIGNMENT_LEFT
CEF_HORIZONTAL_ALIGNMENT_CENTER: Final = cef_horizontal_alignment_t.CEF_HORIZONTAL_ALIGNMENT_CENTER
CEF_HORIZONTAL_ALIGNMENT_RIGHT: Final = cef_horizontal_alignment_t.CEF_HORIZONTAL_ALIGNMENT_RIGHT

class cef_thread_priority_t(enum.IntEnum):
    """
    Thread priority values listed in increasing order of importance.
    """

    TP_BACKGROUND = 0
    """
    Suitable for threads that shouldn't disrupt high priority work.
    """

    TP_NORMAL = 1
    """
    Default priority level.
    """

    TP_DISPLAY = 2
    """
    Suitable for threads which generate data for the display (at ~60Hz).
    """

    TP_REALTIME_AUDIO = 3
    """
    Suitable for low-latency, glitch-resistant audio.
    """

    TP_NUM_VALUES = 4

TP_BACKGROUND: Final = cef_thread_priority_t.TP_BACKGROUND
TP_NORMAL: Final = cef_thread_priority_t.TP_NORMAL
TP_DISPLAY: Final = cef_thread_priority_t.TP_DISPLAY
TP_REALTIME_AUDIO: Final = cef_thread_priority_t.TP_REALTIME_AUDIO
TP_NUM_VALUES: Final = cef_thread_priority_t.TP_NUM_VALUES

class cef_message_loop_type_t(enum.IntEnum):
    """
    Message loop types. Indicates the set of asynchronous events that a message
    loop can process.
    """

    ML_TYPE_DEFAULT = 0
    """
    Supports tasks and timers.
    """

    ML_TYPE_UI = 1
    """
    Supports tasks, timers and native UI events (e.g. Windows messages).
    """

    ML_TYPE_IO = 2
    """
    Supports tasks, timers and asynchronous IO events.
    """

    ML_NUM_VALUES = 3

ML_TYPE_DEFAULT: Final = cef_message_loop_type_t.ML_TYPE_DEFAULT
ML_TYPE_UI: Final = cef_message_loop_type_t.ML_TYPE_UI
ML_TYPE_IO: Final = cef_message_loop_type_t.ML_TYPE_IO
ML_NUM_VALUES: Final = cef_message_loop_type_t.ML_NUM_VALUES

class cef_com_init_mode_t(enum.IntEnum):
    """
    Windows COM initialization mode. Specifies how COM will be initialized for a
    new thread.
    """

    COM_INIT_MODE_NONE = 0
    """
    No COM initialization.
    """

    COM_INIT_MODE_STA = 1
    """
    Initialize COM using single-threaded apartments.
    """

    COM_INIT_MODE_MTA = 2
    """
    Initialize COM using multi-threaded apartments.
    """

COM_INIT_MODE_NONE: Final = cef_com_init_mode_t.COM_INIT_MODE_NONE
COM_INIT_MODE_STA: Final = cef_com_init_mode_t.COM_INIT_MODE_STA
COM_INIT_MODE_MTA: Final = cef_com_init_mode_t.COM_INIT_MODE_MTA

class cef_xml_encoding_type_t(enum.IntEnum):
    """
    Supported XML encoding types. The parser supports ASCII, ISO-8859-1, and
    UTF16 (LE and BE) by default. All other types must be translated to UTF8
    before being passed to the parser. If a BOM is detected and the correct
    decoder is available then that decoder will be used automatically.
    """

    XML_ENCODING_NONE = 0

    XML_ENCODING_UTF8 = 1

    XML_ENCODING_UTF16LE = 2

    XML_ENCODING_UTF16BE = 3

    XML_ENCODING_ASCII = 4

    XML_ENCODING_NUM_VALUES = 5

XML_ENCODING_NONE: Final = cef_xml_encoding_type_t.XML_ENCODING_NONE
XML_ENCODING_UTF8: Final = cef_xml_encoding_type_t.XML_ENCODING_UTF8
XML_ENCODING_UTF16LE: Final = cef_xml_encoding_type_t.XML_ENCODING_UTF16LE
XML_ENCODING_UTF16BE: Final = cef_xml_encoding_type_t.XML_ENCODING_UTF16BE
XML_ENCODING_ASCII: Final = cef_xml_encoding_type_t.XML_ENCODING_ASCII
XML_ENCODING_NUM_VALUES: Final = cef_xml_encoding_type_t.XML_ENCODING_NUM_VALUES

class cef_xml_node_type_t(enum.IntEnum):
    """
    XML node types.
    """

    XML_NODE_UNSUPPORTED = 0

    XML_NODE_PROCESSING_INSTRUCTION = 1

    XML_NODE_DOCUMENT_TYPE = 2

    XML_NODE_ELEMENT_START = 3

    XML_NODE_ELEMENT_END = 4

    XML_NODE_ATTRIBUTE = 5

    XML_NODE_TEXT = 6

    XML_NODE_CDATA = 7

    XML_NODE_ENTITY_REFERENCE = 8

    XML_NODE_WHITESPACE = 9

    XML_NODE_COMMENT = 10

    XML_NODE_NUM_VALUES = 11

XML_NODE_UNSUPPORTED: Final = cef_xml_node_type_t.XML_NODE_UNSUPPORTED
XML_NODE_PROCESSING_INSTRUCTION: Final = cef_xml_node_type_t.XML_NODE_PROCESSING_INSTRUCTION
XML_NODE_DOCUMENT_TYPE: Final = cef_xml_node_type_t.XML_NODE_DOCUMENT_TYPE
XML_NODE_ELEMENT_START: Final = cef_xml_node_type_t.XML_NODE_ELEMENT_START
XML_NODE_ELEMENT_END: Final = cef_xml_node_type_t.XML_NODE_ELEMENT_END
XML_NODE_ATTRIBUTE: Final = cef_xml_node_type_t.XML_NODE_ATTRIBUTE
XML_NODE_TEXT: Final = cef_xml_node_type_t.XML_NODE_TEXT
XML_NODE_CDATA: Final = cef_xml_node_type_t.XML_NODE_CDATA
XML_NODE_ENTITY_REFERENCE: Final = cef_xml_node_type_t.XML_NODE_ENTITY_REFERENCE
XML_NODE_WHITESPACE: Final = cef_xml_node_type_t.XML_NODE_WHITESPACE
XML_NODE_COMMENT: Final = cef_xml_node_type_t.XML_NODE_COMMENT
XML_NODE_NUM_VALUES: Final = cef_xml_node_type_t.XML_NODE_NUM_VALUES

class CefSettings:
    """
    Initialization settings. Specify NULL or 0 to get the recommended default
    values. Many of these and other settings can also configured using command-
    line switches.
    """

    def __init__(self, /) -> None: ...

    no_sandbox: int
    """
    Set to true (1) to disable the sandbox for sub-processes. See
    cef_sandbox_win.h for requirements to enable the sandbox on Windows. Also
    configurable using the "no-sandbox" command-line switch.
    """

    browser_subprocess_path: str
    """
    The path to a separate executable that will be launched for sub-processes.
    If this value is empty on Windows or Linux then the main process
    executable will be used. If this value is empty on macOS then a helper
    executable must exist at "Contents/Frameworks/<app>
    Helper.app/Contents/MacOS/<app> Helper" in the top-level app bundle. See
    the comments on CefExecuteProcess() for details. If this value is
    non-empty then it must be an absolute path. Also configurable using the
    "browser-subprocess-path" command-line switch.
    """

    framework_dir_path: str
    """
    The path to the CEF framework directory on macOS. If this value is empty
    then the framework must exist at "Contents/Frameworks/Chromium Embedded
    Framework.framework" in the top-level app bundle. If this value is
    non-empty then it must be an absolute path. Also configurable using the
    "framework-dir-path" command-line switch.
    """

    main_bundle_path: str
    """
    The path to the main bundle on macOS. If this value is empty then it
    defaults to the top-level app bundle. If this value is non-empty then it
    must be an absolute path. Also configurable using the "main-bundle-path"
    command-line switch.
    """

    multi_threaded_message_loop: int
    """
    Set to true (1) to have the browser process message loop run in a separate
    thread. If false (0) then the CefDoMessageLoopWork() function must be
    called from your application message loop. This option is only supported
    on Windows and Linux.
    """

    external_message_pump: int
    """
    Set to true (1) to control browser process main (UI) thread message pump
    scheduling via the CefBrowserProcessHandler::OnScheduleMessagePumpWork()
    callback. This option is recommended for use in combination with the
    CefDoMessageLoopWork() function in cases where the CEF message loop must
    be integrated into an existing application message loop (see additional
    comments and warnings on CefDoMessageLoopWork). Enabling this option is
    not recommended for most users; leave this option disabled and use either
    the CefRunMessageLoop() function or multi_threaded_message_loop if
    possible.
    """

    windowless_rendering_enabled: int
    """
    Set to true (1) to enable windowless (off-screen) rendering support. Do
    not enable this value if the application does not use windowless rendering
    as it may reduce rendering performance on some systems.
    """

    command_line_args_disabled: int
    """
    Set to true (1) to disable configuration of browser process features using
    standard CEF and Chromium command-line arguments. Configuration can still
    be specified using CEF data structures or via the
    CefApp::OnBeforeCommandLineProcessing() method.
    """

    cache_path: str
    """
    The directory where data for the global browser cache will be stored on
    disk. If this value is non-empty then it must be an absolute path that is
    either equal to or a child directory of CefSettings.root_cache_path. If
    this value is empty then browsers will be created in "incognito mode"
    where in-memory caches are used for storage and no profile-specific data
    is persisted to disk (installation-specific data will still be persisted
    in root_cache_path). HTML5 databases such as localStorage will only
    persist across sessions if a cache path is specified. Can be overridden
    for individual CefRequestContext instances via the
    CefRequestContextSettings.cache_path value. Any child directory value will
    be ignored and the "default" profile (also a child directory) will be used
    instead.
    """

    root_cache_path: str
    """
    The root directory for installation-specific data and the parent directory
    for profile-specific data. All CefSettings.cache_path and
    CefRequestContextSettings.cache_path values must have this parent
    directory in common. If this value is empty and CefSettings.cache_path is
    non-empty then it will default to the CefSettings.cache_path value. Any
    non-empty value must be an absolute path. If both values are empty then
    the default platform-specific directory will be used
    ("~/.config/cef_user_data" directory on Linux, "~/Library/Application
    Support/CEF/User Data" directory on MacOS, "AppData\\Local\\CEF\\User Data"
    directory under the user profile directory on Windows). Use of the default
    directory is not recommended in production applications (see below).

    Multiple application instances writing to the same root_cache_path
    directory could result in data corruption. A process singleton lock based
    on the root_cache_path value is therefore used to protect against this.
    This singleton behavior applies to all CEF-based applications using
    version 120 or newer. You should customize root_cache_path for your
    application and implement CefBrowserProcessHandler::
    OnAlreadyRunningAppRelaunch, which will then be called on any app relaunch
    with the same root_cache_path value.

    Failure to set the root_cache_path value correctly may result in startup
    crashes or other unexpected behaviors (for example, the sandbox blocking
    read/write access to certain files).
    """

    persist_session_cookies: int
    """
    To persist session cookies (cookies without an expiry date or validity
    interval) by default when using the global cookie manager set this value
    to true (1). Session cookies are generally intended to be transient and
    most Web browsers do not persist them. A |cache_path| value must also be
    specified to enable this feature. Also configurable using the
    "persist-session-cookies" command-line switch. Can be overridden for
    individual CefRequestContext instances via the
    CefRequestContextSettings.persist_session_cookies value.
    """

    user_agent: str
    """
    Value that will be returned as the User-Agent HTTP header. If empty the
    default User-Agent string will be used. Also configurable using the
    "user-agent" command-line switch.
    """

    user_agent_product: str
    """
    Value that will be inserted as the product portion of the default
    User-Agent string. If empty the Chromium product version will be used. If
    |userAgent| is specified this value will be ignored. Also configurable
    using the "user-agent-product" command-line switch.
    """

    locale: str
    """
    The locale string that will be passed to WebKit. If empty the default
    locale of "en-US" will be used. This value is ignored on Linux where
    locale is determined using environment variable parsing with the
    precedence order: LANGUAGE, LC_ALL, LC_MESSAGES and LANG. Also
    configurable using the "lang" command-line switch.
    """

    log_file: str
    """
    The directory and file name to use for the debug log. If empty a default
    log file name and location will be used. On Windows and Linux a
    "debug.log" file will be written in the main executable directory. On
    MacOS a "~/Library/Logs/[app name]_debug.log" file will be written where
    [app name] is the name of the main app executable. Also configurable using
    the "log-file" command-line switch.
    """

    log_severity: cef_log_severity_t
    """
    The log severity. Only messages of this severity level or higher will be
    logged. When set to DISABLE no messages will be written to the log file,
    but FATAL messages will still be output to stderr. Also configurable using
    the "log-severity" command-line switch with a value of "verbose", "info",
    "warning", "error", "fatal" or "disable".
    """

    log_items: cef_log_items_t
    """
    The log items prepended to each log line. If not set the default log items
    will be used. Also configurable using the "log-items" command-line switch
    with a value of "none" for no log items, or a comma-delimited list of
    values "pid", "tid", "timestamp" or "tickcount" for custom log items.
    """

    javascript_flags: str
    """
    Custom flags that will be used when initializing the V8 JavaScript engine.
    The consequences of using custom flags may not be well tested. Also
    configurable using the "js-flags" command-line switch.
    """

    resources_dir_path: str
    """
    The fully qualified path for the resources directory. If this value is
    empty the *.pak files must be located in the module directory on
    Windows/Linux or the app bundle Resources directory on MacOS. If this
    value is non-empty then it must be an absolute path. Also configurable
    using the "resources-dir-path" command-line switch.
    """

    locales_dir_path: str
    """
    The fully qualified path for the locales directory. If this value is empty
    the locales directory must be located in the module directory. If this
    value is non-empty then it must be an absolute path. This value is ignored
    on MacOS where pack files are always loaded from the app bundle Resources
    directory. Also configurable using the "locales-dir-path" command-line
    switch.
    """

    remote_debugging_port: int
    """
    Set to a value between 1024 and 65535 to enable remote debugging on the
    specified port. Also configurable using the "remote-debugging-port"
    command-line switch. Specifying 0 via the command-line switch will result
    in the selection of an ephemeral port and the port number will be printed
    as part of the WebSocket endpoint URL to stderr. If a cache directory path
    is provided the port will also be written to the
    <cache-dir>/DevToolsActivePort file. Remote debugging can be accessed by
    loading the chrome://inspect page in Google Chrome. Port numbers 9222 and
    9229 are discoverable by default. Other port numbers may need to be
    configured via "Discover network targets" on the Devices tab.
    """

    uncaught_exception_stack_size: int
    """
    The number of stack trace frames to capture for uncaught exceptions.
    Specify a positive value to enable the
    CefRenderProcessHandler::OnUncaughtException() callback. Specify 0
    (default value) and OnUncaughtException() will not be called. Also
    configurable using the "uncaught-exception-stack-size" command-line
    switch.
    """

    background_color: int
    """
    Background color used for the browser before a document is loaded and when
    no document color is specified. The alpha component must be either fully
    opaque (0xFF) or fully transparent (0x00). If the alpha component is fully
    opaque then the RGB components will be used as the background color. If
    the alpha component is fully transparent for a windowed browser then the
    default value of opaque white be used. If the alpha component is fully
    transparent for a windowless (off-screen) browser then transparent
    painting will be enabled.
    """

    accept_language_list: str
    """
    Comma delimited ordered list of language codes without any whitespace that
    will be used in the "Accept-Language" HTTP request header and
    "navigator.language" JS attribute. Can be overridden for individual
    CefRequestContext instances via the
    CefRequestContextSettings.accept_language_list value.
    """

    cookieable_schemes_list: str
    """
    Comma delimited list of schemes supported by the associated
    CefCookieManager. If |cookieable_schemes_exclude_defaults| is false (0)
    the default schemes ("http", "https", "ws" and "wss") will also be
    supported. Not specifying a |cookieable_schemes_list| value and setting
    |cookieable_schemes_exclude_defaults| to true (1) will disable all loading
    and saving of cookies. These settings will only impact the global
    CefRequestContext. Individual CefRequestContext instances can be
    configured via the CefRequestContextSettings.cookieable_schemes_list and
    CefRequestContextSettings.cookieable_schemes_exclude_defaults values.
    """

    cookieable_schemes_exclude_defaults: int
    """
    Comma delimited list of schemes supported by the associated
    CefCookieManager. If |cookieable_schemes_exclude_defaults| is false (0)
    the default schemes ("http", "https", "ws" and "wss") will also be
    supported. Not specifying a |cookieable_schemes_list| value and setting
    |cookieable_schemes_exclude_defaults| to true (1) will disable all loading
    and saving of cookies. These settings will only impact the global
    CefRequestContext. Individual CefRequestContext instances can be
    configured via the CefRequestContextSettings.cookieable_schemes_list and
    CefRequestContextSettings.cookieable_schemes_exclude_defaults values.
    """

    chrome_policy_id: str
    """
    Specify an ID to enable Chrome policy management via Platform and OS-user
    policies. On Windows, this is a registry key like
    "SOFTWARE\\\\Policies\\\\Google\\\\Chrome". On MacOS, this is a bundle ID like
    "com.google.Chrome". On Linux, this is an absolute directory path like
    "/etc/opt/chrome/policies". Only supported with Chrome style. See
    https://support.google.com/chrome/a/answer/9037717 for details.

    Chrome Browser Cloud Management integration, when enabled via the
    "enable-chrome-browser-cloud-management" command-line flag, will also use
    the specified ID. See https://support.google.com/chrome/a/answer/9116814
    for details.
    """

    chrome_app_icon_id: int
    """
    Specify an ID for an ICON resource that can be loaded from the main
    executable and used when creating default Chrome windows such as DevTools
    and Task Manager. If unspecified the default Chromium ICON (IDR_MAINFRAME
    [101]) will be loaded from libcef.dll. Only supported with Chrome style on
    Windows.
    """

    disable_signal_handlers: int
    """
    Specify whether signal handlers must be disabled on POSIX systems.
    """

    use_views_default_popup: int
    """
    If true use a Views (bare-bones) window instead of a Chrome UI window when
    creating default popups for Chrome style native-hosted (non-Views)
    browsers. This applies when CefLifeSpanHandler::OnBeforePopup has not been
    implemented to provide parent window information for the new popup.
    """

class CefRequestContextSettings:
    """
    Request context initialization settings. Specify NULL or 0 to get the
    recommended default values.
    """

    def __init__(self, /) -> None: ...

    cache_path: str
    """
    The directory where cache data for this request context will be stored on
    disk. If this value is non-empty then it must be an absolute path that is
    either equal to or a child directory of CefSettings.root_cache_path. If
    this value is empty then browsers will be created in "incognito mode"
    where in-memory caches are used for storage and no profile-specific data
    is persisted to disk (installation-specific data will still be persisted
    in root_cache_path). HTML5 databases such as localStorage will only
    persist across sessions if a cache path is specified. To share the global
    browser cache and related configuration set this value to match the
    CefSettings.cache_path value.
    """

    persist_session_cookies: int
    """
    To persist session cookies (cookies without an expiry date or validity
    interval) by default when using the global cookie manager set this value
    to true (1). Session cookies are generally intended to be transient and
    most Web browsers do not persist them. Can be set globally using the
    CefSettings.persist_session_cookies value. This value will be ignored if
    |cache_path| is empty or if it matches the CefSettings.cache_path value.
    """

    accept_language_list: str
    """
    Comma delimited ordered list of language codes without any whitespace that
    will be used in the "Accept-Language" HTTP request header and
    "navigator.language" JS attribute. Can be set globally using the
    CefSettings.accept_language_list value. If all values are empty then
    "en-US,en" will be used. This value will be ignored if |cache_path|
    matches the CefSettings.cache_path value.
    """

    cookieable_schemes_list: str
    """
    Comma delimited list of schemes supported by the associated
    CefCookieManager. If |cookieable_schemes_exclude_defaults| is false (0)
    the default schemes ("http", "https", "ws" and "wss") will also be
    supported. Not specifying a |cookieable_schemes_list| value and setting
    |cookieable_schemes_exclude_defaults| to true (1) will disable all loading
    and saving of cookies. These values will be ignored if |cache_path|
    matches the CefSettings.cache_path value.
    """

    cookieable_schemes_exclude_defaults: int
    """
    Comma delimited list of schemes supported by the associated
    CefCookieManager. If |cookieable_schemes_exclude_defaults| is false (0)
    the default schemes ("http", "https", "ws" and "wss") will also be
    supported. Not specifying a |cookieable_schemes_list| value and setting
    |cookieable_schemes_exclude_defaults| to true (1) will disable all loading
    and saving of cookies. These values will be ignored if |cache_path|
    matches the CefSettings.cache_path value.
    """

class CefBrowserSettings:
    """
    Browser initialization settings. Specify NULL or 0 to get the recommended
    default values. The consequences of using custom values may not be well
    tested. Many of these and other settings can also configured using command-
    line switches.
    """

    def __init__(self, /) -> None: ...

    windowless_frame_rate: int
    """
    The maximum rate in frames per second (fps) that CefRenderHandler::OnPaint
    will be called for a windowless browser. The actual fps may be lower if
    the browser cannot generate frames at the requested rate. The minimum
    value is 1 and the default value is 30. This value can also be changed
    dynamically via CefBrowserHost::SetWindowlessFrameRate.
    """

    standard_font_family: str
    """
    Font settings.
    """

    fixed_font_family: str
    """
    Font settings.
    """

    serif_font_family: str
    """
    Font settings.
    """

    sans_serif_font_family: str
    """
    Font settings.
    """

    cursive_font_family: str
    """
    Font settings.
    """

    fantasy_font_family: str
    """
    Font settings.
    """

    default_font_size: int
    """
    Font settings.
    """

    default_fixed_font_size: int
    """
    Font settings.
    """

    minimum_font_size: int
    """
    Font settings.
    """

    minimum_logical_font_size: int
    """
    Font settings.
    """

    default_encoding: str
    """
    Default encoding for Web content. If empty "ISO-8859-1" will be used. Also
    configurable using the "default-encoding" command-line switch.
    """

    remote_fonts: cef_state_t
    """
    Controls the loading of fonts from remote sources. Also configurable using
    the "disable-remote-fonts" command-line switch.
    """

    javascript: cef_state_t
    """
    Controls whether JavaScript can be executed. Also configurable using the
    "disable-javascript" command-line switch.
    """

    javascript_close_windows: cef_state_t
    """
    Controls whether JavaScript can be used to close windows that were not
    opened via JavaScript. JavaScript can still be used to close windows that
    were opened via JavaScript or that have no back/forward history. Also
    configurable using the "disable-javascript-close-windows" command-line
    switch.
    """

    javascript_access_clipboard: cef_state_t
    """
    Controls whether JavaScript can access the clipboard. Also configurable
    using the "disable-javascript-access-clipboard" command-line switch.
    """

    javascript_dom_paste: cef_state_t
    """
    Controls whether DOM pasting is supported in the editor via
    execCommand("paste"). The |javascript_access_clipboard| setting must also
    be enabled. Also configurable using the "disable-javascript-dom-paste"
    command-line switch.
    """

    image_loading: cef_state_t
    """
    Controls whether image URLs will be loaded from the network. A cached
    image will still be rendered if requested. Also configurable using the
    "disable-image-loading" command-line switch.
    """

    image_shrink_standalone_to_fit: cef_state_t
    """
    Controls whether standalone images will be shrunk to fit the page. Also
    configurable using the "image-shrink-standalone-to-fit" command-line
    switch.
    """

    text_area_resize: cef_state_t
    """
    Controls whether text areas can be resized. Also configurable using the
    "disable-text-area-resize" command-line switch.
    """

    tab_to_links: cef_state_t
    """
    Controls whether the tab key can advance focus to links. Also configurable
    using the "disable-tab-to-links" command-line switch.
    """

    local_storage: cef_state_t
    """
    Controls whether local storage can be used. Also configurable using the
    "disable-local-storage" command-line switch.
    """

    databases_deprecated: cef_state_t
    """
    Controls whether databases can be used. Also configurable using the
    "disable-databases" command-line switch.
    """

    webgl: cef_state_t
    """
    Controls whether WebGL can be used. Note that WebGL requires hardware
    support and may not work on all systems even when enabled. Also
    configurable using the "disable-webgl" command-line switch.
    """

    background_color: int
    """
    Background color used for the browser before a document is loaded and when
    no document color is specified. The alpha component must be either fully
    opaque (0xFF) or fully transparent (0x00). If the alpha component is fully
    opaque then the RGB components will be used as the background color. If
    the alpha component is fully transparent for a windowed browser then the
    CefSettings.background_color value will be used. If the alpha component is
    fully transparent for a windowless (off-screen) browser then transparent
    painting will be enabled.
    """

    chrome_status_bubble: cef_state_t
    """
    Controls whether the Chrome status bubble will be used. Only supported
    with Chrome style. For details about the status bubble see
    https://www.chromium.org/user-experience/status-bubble/
    """

    chrome_zoom_bubble: cef_state_t
    """
    Controls whether the Chrome zoom bubble will be shown when zooming. Only
    supported with Chrome style.
    """

    ax_viewport_collapse: cef_state_t
    """
    Controls whether CDP accessibility tree serialization collapses off-screen
    nodes. When enabled, off-screen landmarks and headings are serialized as
    summaries (role + name only) and other off-screen nodes are pruned.
    This reduces snapshot size for AI agents using Playwright ariaSnapshot().
    WARNING: This collapses the CDP accessibility tree and disables CDP
    dynamic tree updates (nodesUpdated events). The DevTools Accessibility
    panel will show an incomplete tree. Platform screen readers (NVDA, JAWS,
    VoiceOver) are unaffected - they use a separate code path.
    Can also be configured at runtime using
    CefBrowserHost::SetAxViewportCollapse.
    """

class CefCookie:
    """
    Cookie information.
    """

    def __init__(self, /) -> None: ...

    name: str
    """
    The cookie name.
    """

    value: str
    """
    The cookie value.
    """

    domain: str
    """
    If |domain| is empty a host cookie will be created instead of a domain
    cookie. Domain cookies are stored with a leading "." and are visible to
    sub-domains whereas host cookies are not.
    """

    path: str
    """
    If |path| is non-empty only URLs at or below the path will get the cookie
    value.
    """

    secure: int
    """
    If |secure| is true the cookie will only be sent for HTTPS requests.
    """

    httponly: int
    """
    If |httponly| is true the cookie will only be sent for HTTP requests.
    """

    creation: CefBaseTime
    """
    The cookie creation date. This is automatically populated by the system on
    cookie creation.
    """

    last_access: CefBaseTime
    """
    The cookie last access date. This is automatically populated by the system
    on access.
    """

    has_expires: int
    """
    The cookie expiration date is only valid if |has_expires| is true.
    """

    expires: CefBaseTime
    """
    The cookie expiration date is only valid if |has_expires| is true.
    """

    same_site: cef_cookie_same_site_t
    """
    Same site.
    """

    priority: cef_cookie_priority_t
    """
    Priority.
    """

class CefPdfPrintSettings:
    """
    Structure representing PDF print settings. These values match the parameters
    supported by the DevTools Page.printToPDF function. See
    https://chromedevtools.github.io/devtools-protocol/tot/Page/#method-printToPDF
    """

    def __init__(self, /) -> None: ...

    landscape: int
    """
    Set to true (1) for landscape mode or false (0) for portrait mode.
    """

    print_background: int
    """
    Set to true (1) to print background graphics.
    """

    scale: float
    """
    The percentage to scale the PDF by before printing (e.g. .5 is 50%).
    If this value is less than or equal to zero the default value of 1.0
    will be used.
    """

    paper_width: float
    """
    Output paper size in inches. If either of these values is less than or
    equal to zero then the default paper size (letter, 8.5 x 11 inches) will
    be used.
    """

    paper_height: float
    """
    Output paper size in inches. If either of these values is less than or
    equal to zero then the default paper size (letter, 8.5 x 11 inches) will
    be used.
    """

    prefer_css_page_size: int
    """
    Set to true (1) to prefer page size as defined by css. Defaults to false
    (0), in which case the content will be scaled to fit the paper size.
    """

    margin_type: cef_pdf_print_margin_type_t
    """
    Margin type.
    """

    margin_top: float
    """
    Margins in inches. Only used if |margin_type| is set to
    PDF_PRINT_MARGIN_CUSTOM.
    """

    margin_right: float
    """
    Margins in inches. Only used if |margin_type| is set to
    PDF_PRINT_MARGIN_CUSTOM.
    """

    margin_bottom: float
    """
    Margins in inches. Only used if |margin_type| is set to
    PDF_PRINT_MARGIN_CUSTOM.
    """

    margin_left: float
    """
    Margins in inches. Only used if |margin_type| is set to
    PDF_PRINT_MARGIN_CUSTOM.
    """

    page_ranges: str
    """
    Paper ranges to print, one based, e.g., '1-5, 8, 11-13'. Pages are printed
    in the document order, not in the order specified, and no more than once.
    Defaults to empty string, which implies the entire document is printed.
    The page numbers are quietly capped to actual page count of the document,
    and ranges beyond the end of the document are ignored. If this results in
    no pages to print, an error is reported. It is an error to specify a range
    with start greater than end.
    """

    display_header_footer: int
    """
    Set to true (1) to display the header and/or footer. Modify
    |header_template| and/or |footer_template| to customize the display.
    """

    header_template: str
    """
    HTML template for the print header. Only displayed if
    |display_header_footer| is true (1). Should be valid HTML markup with
    the following classes used to inject printing values into them:

    - date: formatted print date
    - title: document title
    - url: document location
    - pageNumber: current page number
    - totalPages: total pages in the document

    For example, "<span class=title></span>" would generate a span containing
    the title.
    """

    footer_template: str
    """
    HTML template for the print footer. Only displayed if
    |display_header_footer| is true (1). Uses the same format as
    |header_template|.
    """

    generate_tagged_pdf: int
    """
    Set to true (1) to generate tagged (accessible) PDF.
    """

    generate_document_outline: int
    """
    Set to true (1) to generate a document outline.
    """

class CefScreenInfo:
    """
    Screen information used when window rendering is disabled. This structure is
    passed as a parameter to CefRenderHandler::GetScreenInfo and should be
    filled in by the client.
    """

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(
        self,
        device_scale_factor: float,
        depth: int,
        depth_per_component: int,
        is_monochrome: bool,
        rect: CefRect,
        available_rect: CefRect,
        /,
    ) -> None: ...
    def Set(
        self,
        device_scale_factor_val: float,
        depth_val: int,
        depth_per_component_val: int,
        is_monochrome_val: bool,
        rect_val: CefRect,
        available_rect_val: CefRect,
        /,
    ) -> None: ...

    device_scale_factor: float
    """
    Device scale factor. Specifies the ratio between physical and logical
    pixels.
    """

    depth: int
    """
    The screen depth in bits per pixel.
    """

    depth_per_component: int
    """
    The bits per color component. This assumes that the colors are balanced
    equally.
    """

    is_monochrome: int
    """
    This can be true for black and white printers.
    """

    rect: CefRect
    """
    This is set from the rcMonitor member of MONITORINFOEX, to whit:
      "A RECT structure that specifies the display monitor rectangle,
      expressed in virtual-screen coordinates. Note that if the monitor
      is not the primary display monitor, some of the rectangle's
      coordinates may be negative values."

    The |rect| and |available_rect| properties are used to determine the
    available surface for rendering popup views.
    """

    available_rect: CefRect
    """
    This is set from the rcWork member of MONITORINFOEX, to whit:
      "A RECT structure that specifies the work area rectangle of the
      display monitor that can be used by applications, expressed in
      virtual-screen coordinates. Windows uses this rectangle to
      maximize an application on the monitor. The rest of the area in
      rcMonitor contains system windows such as the task bar and side
      bars. Note that if the monitor is not the primary display monitor,
      some of the rectangle's coordinates may be negative values".

    The |rect| and |available_rect| properties are used to determine the
    available surface for rendering popup views.
    """

class CefMouseEvent:
    """
    Structure representing mouse event information.
    """

    def __init__(self, /) -> None: ...

    x: int
    """
    X coordinate relative to the left side of the view.
    """

    y: int
    """
    Y coordinate relative to the top side of the view.
    """

    modifiers: int
    """
    Bit flags describing any pressed modifier keys. See
    cef_event_flags_t for values.
    """

class CefKeyEvent:
    """
    Structure representing keyboard event information.
    """

    def __init__(self, /) -> None: ...

    type: cef_key_event_type_t
    """
    The type of keyboard event.
    """

    modifiers: int
    """
    Bit flags describing any pressed modifier keys. See
    cef_event_flags_t for values.
    """

    windows_key_code: int
    """
    The Windows key code for the key event. This value is used by the DOM
    specification. Sometimes it comes directly from the event (i.e. on
    Windows) and sometimes it's determined using a mapping function. See
    WebCore/platform/chromium/KeyboardCodes.h for the list of values.
    """

    native_key_code: int
    """
    The actual key code genenerated by the platform.
    """

    is_system_key: int
    """
    Indicates whether the event is considered a "system key" event (see
    http://msdn.microsoft.com/en-us/library/ms646286(VS.85).aspx for details).
    This value will always be false on non-Windows platforms.
    """

    character: int
    """
    The character generated by the keystroke.
    """

    unmodified_character: int
    """
    Same as |character| but unmodified by any concurrently-held modifiers
    (except shift). This is useful for working out shortcut keys.
    """

    focus_on_editable_field: int
    """
    True if the focus is currently on an editable field on the page. This is
    useful for determining if standard key events should be intercepted.
    """

class CefCursorInfo:
    """
    Structure representing cursor information. |buffer| will be
    |size.width|*|size.height|*4 bytes in size and represents a BGRA image with
    an upper-left origin.
    """

    def __init__(self, /) -> None: ...

    hotspot: CefPoint

    image_scale_factor: float

    size: CefSize

    @property
    def buffer(self, /) -> memoryview | None: ...

class CefPopupFeatures:
    """
    Popup window features.
    """

    def __init__(self, /) -> None: ...

    x: int
    xSet: int
    y: int
    ySet: int
    width: int
    widthSet: int
    height: int
    heightSet: int

    isPopup: int
    """
    True (1) if browser interface elements should be hidden.
    """

class CefBoxLayoutSettings:
    """
    Settings used when initializing a CefBoxLayout.
    """

    def __init__(self, /) -> None: ...

    horizontal: int
    """
    If true (1) the layout will be horizontal, otherwise the layout will be
    vertical.
    """

    inside_border_horizontal_spacing: int
    """
    Adds additional horizontal space between the child view area and the host
    view border.
    """

    inside_border_vertical_spacing: int
    """
    Adds additional vertical space between the child view area and the host
    view border.
    """

    inside_border_insets: CefInsets
    """
    Adds additional space around the child view area.
    """

    between_child_spacing: int
    """
    Adds additional space between child views.
    """

    main_axis_alignment: cef_axis_alignment_t
    """
    Specifies where along the main axis the child views should be laid out.
    """

    cross_axis_alignment: cef_axis_alignment_t
    """
    Specifies where along the cross axis the child views should be laid out.
    """

    minimum_cross_axis_size: int
    """
    Minimum cross axis size.
    """

    default_flex: int
    """
    Default flex for views when none is specified via CefBoxLayout methods.
    Using the preferred size as the basis, free space along the main axis is
    distributed to views in the ratio of their flex weights. Similarly, if the
    views will overflow the parent, space is subtracted in these ratios. A
    flex of 0 means this view is not resized. Flex values must not be
    negative.
    """

class CefAudioParameters:
    """
    Structure representing the audio parameters for setting up the audio
    handler.
    """

    def __init__(self, /) -> None: ...

    channel_layout: cef_channel_layout_t
    """
    Layout of the audio channels
    """

    sample_rate: int
    """
    Sample rate
    """

    frames_per_buffer: int
    """
    Number of frames per buffer
    """

class CefMediaSinkDeviceInfo:
    """
    Device information for a MediaSink object.
    """

    def __init__(self, /) -> None: ...

    ip_address: str
    port: int
    model_name: str
