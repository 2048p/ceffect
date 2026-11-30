# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import enum
from typing import Final, overload
from ..internal.cef_time_wrappers import CefBaseTime
from ..internal.cef_types_wrappers import CefPoint, CefRect, CefSize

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
ERR_UPLOAD_STREAM_REWIND_NOT_SUPPORTED: Final = cef_errorcode_t.ERR_UPLOAD_STREAM_REWIND_NOT_SUPPORTED
ERR_CONTEXT_SHUT_DOWN: Final = cef_errorcode_t.ERR_CONTEXT_SHUT_DOWN
ERR_BLOCKED_BY_RESPONSE: Final = cef_errorcode_t.ERR_BLOCKED_BY_RESPONSE
ERR_CLEARTEXT_NOT_PERMITTED: Final = cef_errorcode_t.ERR_CLEARTEXT_NOT_PERMITTED
ERR_BLOCKED_BY_CSP: Final = cef_errorcode_t.ERR_BLOCKED_BY_CSP
ERR_BLOCKED_BY_ORB: Final = cef_errorcode_t.ERR_BLOCKED_BY_ORB
ERR_NETWORK_ACCESS_REVOKED: Final = cef_errorcode_t.ERR_NETWORK_ACCESS_REVOKED
ERR_BLOCKED_BY_FINGERPRINTING_PROTECTION: Final = cef_errorcode_t.ERR_BLOCKED_BY_FINGERPRINTING_PROTECTION
ERR_BLOCKED_IN_INCOGNITO_BY_ADMINISTRATOR: Final = cef_errorcode_t.ERR_BLOCKED_IN_INCOGNITO_BY_ADMINISTRATOR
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
