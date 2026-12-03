:orphan:

.. _hybrid-syslog-tls:

Configure hybrid post-quantum TLS for Syslog
============================================

Question
--------

Do recent reports about RSA require replacing my Syslog certificates, and
how can I use a hybrid key exchange now?

Answer
------

Use a hybrid TLS 1.3 key exchange for Syslog messages that need to remain
confidential for years. Both endpoints must support the same group.
``X25519MLKEM768`` combines X25519 with ML-KEM-768. You can use it with your
existing RSA or ECDSA certificates while you plan changes to authentication.

Details
-------

The December 2026 `joint statement on cryptographic advances`_ calls for
faster migration. It does not report a practical break of RSA. If RSA
factorization becomes practical, an attacker could derive an RSA certificate's
private key and impersonate that endpoint in new connections. That alone
would not recover the session keys of previously recorded connections that
used ephemeral elliptic-curve key exchange. ML-KEM does not rely on
factoring. The hybrid group protects the key exchange. A connection using
an RSA or ECDSA certificate still relies on that certificate algorithm and
its trust chain for authentication. Plan a separate migration to
post-quantum signatures, and verify certificate support on both peers
and across the trust chain.

This procedure applies to **Syslog Forwarding** over TCP with TLS on
versions 26.07 and later that bundle OpenSSL 3.5. It also applies on the
18.4a/18.4b WinSyslog, 15.4a/15.4b MonitorWare Agent, 19.4a/19.4b
EventReporter, and 8.4a/8.4b rsyslog Windows Agent maintenance releases.
The original WinSyslog 18.4 with no letter suffix uses OpenSSL 3.2 and
does not support this group.

.. only:: winsyslog or winsyslog_j or mwagent or rsyslog

   You can also apply the procedure to the **Syslog Listener** in products
   and editions that provide it. In rsyslog Windows Agent, the listener
   is available in the Enterprise and Trial editions.

DTLS, RELP, and HTTPS use separate settings. In particular, HTTPS
connections handled by Windows depend on its TLS provider and policy.

Action path
-----------

1. **Keep existing devices connected.** Enable TCP with TLS and allow
   TLS 1.3. OpenSSL 3.5 offers the hybrid group by default on the sending
   side. Leave the default groups in place if older peers must continue
   to connect. Review any existing ``Curves`` or ``Groups`` entry, since
   it replaces the default group list. A successful connection in this
   mode may use a classical group.

2. **Require the hybrid group on a link you control.** Set a minimum of
   TLS 1.3 and allow only ``X25519MLKEM768``. Configure the peer to support
   that group. Use **Use OpenSSL configuration commands** in the advanced
   TLS settings. For a configuration file, add the following inside the
   existing action or service block. Merge the two entries with any
   existing ``tlsconfigcommands`` group, update the count, and remove any
   conflicting protocol or group settings.

   .. code-block:: text

      $nTLSUseConfigurationCommands on
      groupsetting(name="tlsconfigcommands" nTLSConfigCommandCount="2") {
          $szConfigurationCommand_1 MinProtocol
          $szConfigurationValue_1 TLSv1.3
          $szConfigurationCommand_2 Curves
          $szConfigurationValue_2 X25519MLKEM768
      }

   ``Curves`` is the OpenSSL alias for ``Groups``. These settings require
   the hybrid key exchange without changing certificate authentication.
   Keep the CA and peer identity checks for the connection.

3. **Check the settings and the handshake.** After applying the settings,
   review the service debug log and confirm both configuration commands
   succeeded. The forwarding action can continue if a command fails.
   Send a test message over the actual link and confirm delivery. For
   the forwarding action, use a test receiver that can report the
   negotiated group or accept only that group.

.. only:: winsyslog or winsyslog_j or mwagent or rsyslog

   On the listener, set ``nTLSFailOnConfigCommandError`` to ``1`` to
   reject invalid TLS settings. From a test client with OpenSSL 3.5 or
   later, connect to the listener using its real DNS name and trusted CA.

   .. code-block:: text

      openssl s_client -connect logs.example.net:6514 -servername logs.example.net -verify_hostname logs.example.net -CAfile ca.pem -verify_return_error -tls1_3 -groups X25519MLKEM768 -brief

   Add ``-cert`` and ``-key`` with the test client's certificate and key
   if the listener requires client authentication. The output should
   report TLS 1.3 and the negotiated group ``X25519MLKEM768``. For a
   listener configured to require the hybrid group, repeat with
   ``-groups X25519`` and confirm that the handshake fails. The TLS
   version or cipher suite alone does not identify the key exchange.

Related information
-------------------

- `Joint statement on cryptographic advances`_
- `RFC 10024 on hybrid TLS 1.3 key exchange`_
- `OpenSSL configuration command reference`_

.. _joint statement on cryptographic advances: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
.. _RFC 10024 on hybrid TLS 1.3 key exchange: https://datatracker.ietf.org/doc/html/rfc10024
.. _OpenSSL configuration command reference: https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/
