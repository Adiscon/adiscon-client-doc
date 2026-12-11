:orphan:

.. _hybrid-syslog-tls:

Configure hybrid post-quantum TLS for Syslog
============================================

Question
--------

What can I configure today to protect Syslog traffic if RSA is broken?

Answer
------

In response to the December 2026 `joint statement on cryptographic
advances`_, start with Syslog links that carry sensitive data between
systems you control.

1. Require TLS 1.3 with ``X25519MLKEM768`` on the link to protect the
   session keys. The group combines X25519 and ML-KEM-768. Act now on
   logs that must stay confidential for years. Attackers can record
   encrypted traffic today and read it later if they break the
   classical key exchange.
2. Use ECDSA certificates and an ECDSA trust chain for the link to
   remove its dependence on RSA for peer authentication. Verify the
   destination name and keep mutual TLS configured where required.

If replacing certificates will take longer, deploy the hybrid group
first. This protects session keys while you prepare the certificate
migration. With an RSA certificate or a trust chain that uses RSA
signatures, a practical RSA break could still let an attacker
impersonate a peer on new connections.

Details
-------

The joint statement calls for faster migration and does not report a
practical break of RSA. If RSA factorization becomes practical, an
attacker could derive an RSA private key. That result alone would not
recover session keys from recorded connections that used ephemeral
elliptic-curve key exchange. ML-KEM and ECDSA do not rely on RSA
factorization. ECDSA is a step for the RSA scenario. For protection
against a future quantum attack on authentication, plan a separate
migration to post-quantum signatures that your peers and certificate
infrastructure can verify.

Use release 26.11 or later with OpenSSL 3.5 for this procedure. On the
maintenance lines, use WinSyslog 18.4b, MonitorWare Agent 15.4b,
EventReporter 19.4b, or rsyslog Windows Agent 8.4b or a later maintenance
build with the same capabilities. These releases include the destination
certificate and identity checks used in the forwarding steps below.
Some earlier releases support the hybrid group. Update those releases
before relying on this procedure for peer authentication.

These steps apply to **Syslog Forwarding** over TCP with TLS. DTLS,
RELP, and HTTPS use separate settings. HTTPS connections handled by
Windows depend on its TLS provider and policy.

.. only:: winsyslog or winsyslog_j or mwagent or rsyslog

   Apply the listener steps to **Syslog Listener** where it is
   available. In rsyslog Windows Agent, it is available in the
   Enterprise and Trial editions.

Action path
-----------

1. **Prepare the certificates and trust settings.** Obtain an ECDSA
   server certificate whose subject alternative name matches the DNS
   name or IP address configured in the forwarding action. If you
   manage the CA and both peers, use P-384 for new ECDSA keys where
   both peers support it. Use ECDSA signatures on the issued
   certificates and ECDSA keys for the issuing and trusted CA
   certificates. An ECDSA server certificate signed by an RSA CA
   still leaves an RSA dependency.

   A private ECDSA CA is usually the simplest option when you manage
   both peers, especially for mutual TLS. A public CA also works for
   server authentication if the entire chain uses ECDSA. For example,
   Let's Encrypt offers an ECDSA path to ISRG Root X2.
   Configure the forwarding peer to trust that ECDSA path. Exclude an
   alternate path signed by an RSA CA, such as a path to ISRG Root X1.
   Check the actual chain again after certificate renewal.

   In the forwarding action, enable TCP with TLS, select **Use
   Certificate** as the TLS mode, and set **CA PEM** to a file containing only the
   intended ECDSA CA certificates. Use the actual destination name from the
   certificate. For mutual TLS, configure the forwarding action's
   **Certificate PEM** and **Key PEM** with its ECDSA client
   certificate and matching private key.

   .. only:: winsyslog or winsyslog_j or mwagent or rsyslog

      On the Syslog Listener, set **Certificate PEM** and **Key PEM**
      to the ECDSA server certificate and matching private key.
      Include any intermediate certificates the sender needs in the
      sender's **CA PEM** file. For mutual TLS, set the listener's
      **CA PEM** to a file containing only the intended ECDSA CA
      certificates and use
      **x509/name** with the expected client names. Set
      ``nTLSLegacyPeerNameMatch`` and ``nTLSAllowExpiredCerts`` to
      ``0`` to require name matching and reject expired client
      certificates.

2. **Require the hybrid group.** In the advanced TLS settings, enable
   **Use OpenSSL configuration commands**. For a configuration file,
   add the following inside the existing action or service block.
   Merge the two entries with any existing ``tlsconfigcommands``
   group, update the count, and remove conflicting protocol or group
   settings.

   .. code-block:: text

      $nTLSUseConfigurationCommands on
      groupsetting(name="tlsconfigcommands" nTLSConfigCommandCount="2") {
          $szConfigurationCommand_1 MinProtocol
          $szConfigurationValue_1 TLSv1.3
          $szConfigurationCommand_2 Curves
          $szConfigurationValue_2 X25519MLKEM768
      }

   ``Curves`` is an alias for ``Groups``. Configure the peer to allow
   TLS 1.3 and the same group. If an older peer must stay connected,
   retain the default group list for that link until the peer is
   upgraded. A link using the defaults can still negotiate a
   classical group.

   .. only:: winsyslog or winsyslog_j or mwagent or rsyslog

      On the listener, set ``nTLSFailOnConfigCommandError`` to ``1``
      so invalid TLS commands prevent TLS from starting.

3. **Verify the live link before relying on it.** Review the service
   debug log to confirm both commands succeeded. The forwarding
   action can continue when a command fails. Send a test message over
   the actual link and confirm delivery. For the forwarding action,
   use a test receiver that reports the negotiated group or accepts
   only that group. Confirm that the peer presents the intended ECDSA
   certificate and that verification uses the intended chain. For
   mutual TLS, check both chains. Inspect each certificate in the
   active chain, including the trust anchor, to verify that its public
   key and issuer signature use ECDSA.

   .. only:: winsyslog or winsyslog_j or mwagent or rsyslog

      From a test client with OpenSSL 3.5 or later, connect to the
      listener with its real DNS name and the intended ECDSA CA file.

      .. code-block:: text

         openssl s_client -connect logs.example.net:6514 -servername logs.example.net -verify_hostname logs.example.net -CAfile ecdsa-ca.pem -no-CApath -no-CAstore -verify_return_error -tls1_3 -groups X25519MLKEM768 -brief

      For mutual TLS, add ``-cert`` and ``-key`` with the test
      client's ECDSA certificate and key. Check that certificate
      verification succeeds and the negotiated group is
      ``X25519MLKEM768``. Repeat with ``-groups X25519`` and
      confirm that a listener configured to require the hybrid group
      rejects the connection. The TLS version or cipher suite alone
      does not identify the key exchange.

Related information
-------------------

- `Joint statement on cryptographic advances`_
- `NSA guidance on accelerating the transition to post-quantum cryptography`_
- `RFC 10024 on hybrid TLS 1.3 key exchange`_
- `OpenSSL configuration command reference`_
- `Let's Encrypt certificate chains`_

.. _joint statement on cryptographic advances: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
.. _NSA guidance on accelerating the transition to post-quantum cryptography: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
.. _RFC 10024 on hybrid TLS 1.3 key exchange: https://datatracker.ietf.org/doc/html/rfc10024
.. _OpenSSL configuration command reference: https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/
.. _Let's Encrypt certificate chains: https://letsencrypt.org/certificates/
