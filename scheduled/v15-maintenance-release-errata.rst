:orphan:

.. _v15-maintenance-release-errata:

Known Issues in Selected Maintenance Builds
===========================================

Question
--------

Which known issues can affect the listed maintenance builds?

Answer
------

The build numbers below identify source-confirmed affected builds when the
named service or feature is used. They do not establish that these builds were
made available to customers or included in distributed installers. Earlier
affected builds and the first corrected shipping builds have not been
confirmed. Restrict access to the affected services and follow the interim
mitigation for each issue. Contact Adiscon Support to confirm whether a
corrected installer is available.

Details
-------

.. only:: mwagent or winsyslog or winsyslog_j or eventreporter or rsyslog

   **MonitorWare Echo Reply**

   Malformed or incomplete requests to the MonitorWare Echo Reply service can
   increase memory use, interrupt the service, or delay a service stop while a
   connection remains incomplete.

   **Affected builds:**

   .. only:: mwagent

      - MonitorWare Agent ``15.4.0.577``.

   .. only:: winsyslog or winsyslog_j

      - WinSyslog ``18.4.0.662``.

   .. only:: eventreporter

      - EventReporter ``19.4.0.497``.

   .. only:: rsyslog

      - rsyslog Windows Agent ``8.4.0.241``.

   **Mitigation:** Disable the service if it is not needed. Otherwise, limit
   network access to trusted monitoring peers.

.. only:: mwagent

   **Passive Syslog Listener**

   When communication checking is enabled, a client may receive and consume
   queued records without completing the configured response exchange.

   **Affected build:** MonitorWare Agent ``15.4.0.576``.

   **Mitigation:** Limit listener access to trusted clients. Where available,
   require authenticated TLS and validate client certificates.

.. only:: mwagent or winsyslog or winsyslog_j or eventreporter or rsyslog

   **Encrypted TLS and DTLS forwarding**

   Certificate-based encrypted forwarding may fail to verify that the remote
   collector is the intended destination. This can expose forwarded messages
   to an impersonating collector. Explicit anonymous mode intentionally does
   not authenticate forwarding destinations.

   .. only:: mwagent or winsyslog or winsyslog_j or eventreporter

      SMTP connections that use implicit TLS or STARTTLS may have the same
      outbound certificate-verification issue, which can expose email content
      and SMTP authentication credentials to an impersonating mail server.

   **Affected builds:**

   .. only:: mwagent

      - MonitorWare Agent ``15.4.0.577``.

   .. only:: winsyslog or winsyslog_j

      - WinSyslog ``18.4.0.662``.

   .. only:: eventreporter

      - EventReporter ``19.4.0.497``.

   .. only:: rsyslog

      - rsyslog Windows Agent ``8.4.0.241``.

   **Mitigation:** Until a corrected build is installed, disable affected
   encrypted forwarding if it cannot be restricted to trusted networks and
   intended peers. Do not use anonymous mode when destination authentication
   is required.

   .. only:: mwagent or winsyslog or winsyslog_j or eventreporter

      Until a corrected build is installed, disable affected SMTP delivery if
      it cannot be restricted to a trusted network and the intended mail
      server.

   After installing a corrected build, configure trusted certificate
   authorities in the OpenSSL trust store used by the product, and ensure each
   TLS server certificate identifies its destination DNS name or IP address
   in a subject alternative name (SAN). These settings do not protect an
   affected build from this verification defect.

.. only:: winsyslog or winsyslog_j or mwagent or rsyslog

   **Compressed TCP and TLS Syslog input**

   Incomplete or malformed compressed Syslog messages can interrupt the
   service that receives them.

   **Affected builds:**

   .. only:: winsyslog or winsyslog_j

      - WinSyslog ``18.4.0.661``.

   .. only:: mwagent

      - MonitorWare Agent ``15.4.0.576``.

   .. only:: rsyslog

      - rsyslog Windows Agent ``8.4.0.240`` Enterprise and Trial editions.

   **Mitigation:** Restrict listener access to intended senders. Use
   authenticated TLS when messages arrive over an untrusted network.

.. only:: winsyslog or winsyslog_j or mwagent or rsyslog

   **TLS input with expired client certificates**

   When a TLS input is configured to accept expired certificates and to check
   the client identity, a sender with an expired certificate from a trusted
   certificate authority may be accepted even when it is not an allowed peer.

   **Affected builds:**

   .. only:: winsyslog or winsyslog_j

      - WinSyslog ``18.4.0.661``.

   .. only:: mwagent

      - MonitorWare Agent ``15.4.0.576``. Passive Syslog input is also affected
        when configured with these certificate settings.

   .. only:: rsyslog

      - rsyslog Windows Agent ``8.4.0.240`` Enterprise and Trial editions.

   **Mitigation:** Disable acceptance of expired client certificates, renew
   legitimate certificates, and restrict listener access to intended senders.

Action path
-----------

1. Check whether the affected service or feature is enabled in your
   installation.
2. Apply the mitigation for that service while arranging an update.
3. Contact Adiscon Support to confirm the corrected build for your product and
   edition before upgrading.

Related information
-------------------

- :doc:`Incoming TLS listener certificate files <tls-listener-certificate-files>`

.. only:: mwagent

   .. only:: html

      For MonitorWare Agent, see the `Passive Syslog Listener <../../mwagentspecific/passivesysloglistener.html>`_
      and `Syslog server <../../mwagentspecific/syslogserver.html>`_
      configuration sections in the product manual.

   .. only:: not html

      For MonitorWare Agent, see the Passive Syslog Listener and Syslog server
      configuration sections in the product manual.
